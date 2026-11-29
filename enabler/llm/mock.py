"""A free stand-in model for dry runs and tests."""
from __future__ import annotations

import itertools
from typing import Any

from enabler.llm.base import LLMClientBase, LLMResponse, register_provider
from enabler.situations.actions import ActionCall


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
            return LLMResponse("mock note", self.model)
        t = tools[0]
        args = {k: s["enum"][0] for k, s in t["parameters"]["properties"].items() if "enum" in s}
        return LLMResponse("mock reasoning", self.model, [ActionCall(t["name"], args)])
