"""One interface to every model provider.

Providers: `anthropic` (Claude), `openai_compat` (OpenAI and any OpenAI-compatible
server: vLLM, Ollama, local Qwen), `mock` (fixed replies, for dry runs and tests).
Add more with `@register_provider("name")`.
"""
from __future__ import annotations

import itertools
import os
from dataclasses import dataclass
from typing import Any, Protocol

from enabler.registry import Registry


@dataclass
class LLMResponse:
    text: str
    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    stop_reason: str | None = None


class LLMClient(Protocol):
    model: str

    def complete(self, system: str, messages: list[dict[str, Any]]) -> LLMResponse: ...


PROVIDERS = Registry("llm provider")


def register_provider(name: str):
    return PROVIDERS.register(name)


def create_llm(cfg: dict[str, Any]) -> LLMClient:
    """Build a client from a config block, e.g. {provider: anthropic, model: claude-opus-5-5}."""
    return PROVIDERS.get(cfg["provider"])(cfg)


@register_provider("anthropic")
class AnthropicClient:
    def __init__(self, cfg: dict[str, Any]) -> None:
        import anthropic

        self.model = cfg.get("model", "claude-opus-5-5")
        self.max_tokens = cfg.get("max_tokens", 16000)
        self.effort = cfg.get("effort")
        # The SDK retries 429/5xx with exponential backoff.
        self._client = anthropic.Anthropic(max_retries=cfg.get("max_retries", 5))

    def complete(self, system: str, messages: list[dict[str, Any]]) -> LLMResponse:
        kwargs: dict[str, Any] = dict(
            model=self.model, max_tokens=self.max_tokens, system=system, messages=messages
        )
        if self.effort:
            kwargs["output_config"] = {"effort": self.effort}
        r = self._client.messages.create(**kwargs)
        text = "".join(b.text for b in r.content if b.type == "text")
        return LLMResponse(text, r.model, r.usage.input_tokens, r.usage.output_tokens, r.stop_reason)


@register_provider("openai_compat")
class OpenAICompatClient:
    def __init__(self, cfg: dict[str, Any]) -> None:
        from openai import OpenAI

        self.model = cfg["model"]
        api_key = os.environ.get(cfg.get("api_key_env", "OPENAI_API_KEY"), "EMPTY")
        self._client = OpenAI(
            base_url=cfg.get("base_url"), api_key=api_key, max_retries=cfg.get("max_retries", 5)
        )
        self.params = {k: cfg[k] for k in ("temperature", "max_tokens") if k in cfg}

    def complete(self, system: str, messages: list[dict[str, Any]]) -> LLMResponse:
        r = self._client.chat.completions.create(
            model=self.model,
            messages=[{"role": "system", "content": system}, *messages],
            **self.params,
        )
        choice = r.choices[0]
        usage = r.usage
        return LLMResponse(
            choice.message.content or "",
            r.model,
            usage.prompt_tokens if usage else 0,
            usage.completion_tokens if usage else 0,
            choice.finish_reason,
        )


@register_provider("mock")
class MockClient:
    """Cycles through `replies`. Free; use it to dry-run a config."""

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.model = cfg.get("model", "mock")
        self._replies = itertools.cycle(cfg.get("replies", ['{"reasoning": "mock", "action": "C"}']))

    def complete(self, system: str, messages: list[dict[str, Any]]) -> LLMResponse:
        return LLMResponse(next(self._replies), self.model, stop_reason="end_turn")
