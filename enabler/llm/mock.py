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
    with simple values: the first enum value, 1 for the first number and 0 for any other
    (so "how many of each" tools stay small), the first choice for lists, "mock" for free text.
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
        args, first_int = {}, True
        for k, s in t["parameters"]["properties"].items():
            args[k] = _simple_value(s)
            if s.get("type") == "integer" and "enum" not in s:
                args[k], first_int = (1 if first_int else 0), False
        return LLMResponse("mock reasoning", self.model, [ActionCall(t["name"], args)])


def _simple_value(schema: dict[str, Any]) -> Any:
    if "enum" in schema:
        return schema["enum"][0]
    kind = schema.get("type")
    if kind == "integer":
        return 1
    if kind == "boolean":
        return False
    if kind == "array":
        return [schema["items"]["enum"][0]]
    return "mock"
