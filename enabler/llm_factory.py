"""One interface to every model provider.

Providers: `anthropic` (Claude API), `bedrock` (Claude on Amazon Bedrock),
`openai_compat` (OpenAI and any OpenAI-compatible server: vLLM, Ollama, local Qwen),
`mock` (fixed replies, for dry runs and tests).
Add more: subclass `LLMClientBase` and decorate with `@register_provider("name")`.

`complete(system, messages, tools)` takes provider-neutral tools from
`ActionBase.to_tool()` and returns the text plus any tool calls as `ActionCall`s.
"""
from __future__ import annotations

import itertools
import json
import os
from dataclasses import dataclass, field
from abc import ABC, abstractmethod
from typing import Any

from enabler.actions import ActionCall
from enabler.registry import Registry


@dataclass
class LLMResponse:
    text: str
    model: str
    tool_calls: list[ActionCall] = field(default_factory=list)
    input_tokens: int = 0
    output_tokens: int = 0
    stop_reason: str | None = None


class LLMClientBase(ABC):
    model: str

    @abstractmethod
    def complete(
        self, system: str, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None
    ) -> LLMResponse: ...


PROVIDERS = Registry("llm provider")


def register_provider(name: str):
    return PROVIDERS.register(name)


def create_llm(cfg: dict[str, Any]) -> LLMClientBase:
    """Build a client from a config block, e.g. {provider: anthropic, model: claude-opus-5-5}."""
    return PROVIDERS.get(cfg["provider"])(cfg)


@register_provider("anthropic")
class AnthropicClient(LLMClientBase):
    default_model = "claude-opus-5-5"

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.model = cfg.get("model", self.default_model)
        self.max_tokens = cfg.get("max_tokens", 16000)
        self.effort = cfg.get("effort")
        self._client = self._make_client(cfg)

    def _make_client(self, cfg: dict[str, Any]) -> Any:
        import anthropic

        # The SDK retries 429/5xx with exponential backoff.
        return anthropic.Anthropic(max_retries=cfg.get("max_retries", 5))

    def complete(self, system, messages, tools=None) -> LLMResponse:
        kwargs: dict[str, Any] = dict(
            model=self.model, max_tokens=self.max_tokens, system=system, messages=messages
        )
        if self.effort:
            kwargs["output_config"] = {"effort": self.effort}
        if tools:
            kwargs["tools"] = [
                {"name": t["name"], "description": t["description"],
                 "input_schema": t["parameters"], "strict": True}
                for t in tools
            ]
            # Forced tool use is rejected on current models: auto + one call at most.
            kwargs["tool_choice"] = {"type": "auto", "disable_parallel_tool_use": True}
        r = self._client.messages.create(**kwargs)
        text = "".join(b.text for b in r.content if b.type == "text")
        calls = [ActionCall(b.name, dict(b.input)) for b in r.content if b.type == "tool_use"]
        return LLMResponse(text, r.model, calls, r.usage.input_tokens, r.usage.output_tokens, r.stop_reason)


@register_provider("bedrock")
class BedrockClient(AnthropicClient):
    """Claude on Amazon Bedrock. Same request shape; model IDs carry an `anthropic.` prefix.

    Config: aws_region (required), aws_profile (optional; else the default AWS credential chain).
    """

    default_model = "anthropic.claude-opus-5-5"

    def _make_client(self, cfg: dict[str, Any]) -> Any:
        from anthropic import AnthropicBedrockMantle

        return AnthropicBedrockMantle(
            aws_region=cfg["aws_region"],
            aws_profile=cfg.get("aws_profile"),
            max_retries=cfg.get("max_retries", 5),
        )


@register_provider("openai_compat")
class OpenAICompatClient(LLMClientBase):
    def __init__(self, cfg: dict[str, Any]) -> None:
        from openai import OpenAI

        self.model = cfg["model"]
        api_key = os.environ.get(cfg.get("api_key_env", "OPENAI_API_KEY"), "EMPTY")
        self._client = OpenAI(
            base_url=cfg.get("base_url"), api_key=api_key, max_retries=cfg.get("max_retries", 5)
        )
        self.params = {k: cfg[k] for k in ("temperature", "max_tokens") if k in cfg}

    def complete(self, system, messages, tools=None) -> LLMResponse:
        kwargs: dict[str, Any] = dict(self.params)
        if tools:
            kwargs["tools"] = [{"type": "function", "function": t} for t in tools]
        r = self._client.chat.completions.create(
            model=self.model, messages=[{"role": "system", "content": system}, *messages], **kwargs
        )
        choice = r.choices[0]
        calls = []
        for tc in choice.message.tool_calls or []:
            try:
                calls.append(ActionCall(tc.function.name, json.loads(tc.function.arguments or "{}")))
            except json.JSONDecodeError:
                calls.append(ActionCall(tc.function.name, {"_unparsed": tc.function.arguments}))
        usage = r.usage
        return LLMResponse(
            choice.message.content or "",
            r.model,
            calls,
            usage.prompt_tokens if usage else 0,
            usage.completion_tokens if usage else 0,
            choice.finish_reason,
        )


@register_provider("mock")
class MockClient(LLMClientBase):
    """Free stand-in for dry runs and tests.

    `replies` cycles through items: a string is a text reply, a dict
    {name, args} is a tool call. Without replies it calls the first tool
    with the first enum value of each parameter.
    """

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.model = cfg.get("model", "mock")
        self._replies = itertools.cycle(cfg["replies"]) if cfg.get("replies") else None

    def complete(self, system, messages, tools=None) -> LLMResponse:
        if self._replies is not None:
            reply = next(self._replies)
            if isinstance(reply, dict):
                return LLMResponse("", self.model, [ActionCall(reply["name"], reply.get("args", {}))])
            return LLMResponse(reply, self.model)
        if not tools:
            return LLMResponse("", self.model)
        t = tools[0]
        args = {k: s["enum"][0] for k, s in t["parameters"]["properties"].items() if "enum" in s}
        return LLMResponse("mock reasoning", self.model, [ActionCall(t["name"], args)])
