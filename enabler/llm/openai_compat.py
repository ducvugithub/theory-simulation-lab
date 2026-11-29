"""OpenAI and any OpenAI-compatible server (vLLM, Ollama, local Qwen)."""
from __future__ import annotations

import json
import os
from typing import Any

from enabler.llm.base import LLMClientBase, LLMResponse, register_provider
from enabler.situations.actions import ActionCall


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
