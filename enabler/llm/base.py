"""The interface every model provider implements, and the provider registry.

`complete(system, messages, tools)` takes provider-neutral tools from
`ActionBase.to_tool()` and returns the text plus any tool calls as `ActionCall`s.
Add a provider: subclass `LLMClientBase`, decorate with `@register_provider("name")`,
and import its module in `enabler/llm/factory.py`.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from enabler.registry import Registry
from enabler.situations.actions import ActionCall


@dataclass
class LLMResponse:
    text: str
    model: str
    tool_calls: list[ActionCall] = field(default_factory=list)
    input_tokens: int = 0
    output_tokens: int = 0
    stop_reason: str | None = None
    thinking: str = ""  # the model's thinking summary, when the provider returns one
    thinking_overflow: bool = False  # thinking hit its token limit; the reply came from a call without thinking


class LLMClientBase(ABC):
    model: str

    @abstractmethod
    def complete(
        self, system: str, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None = None
    ) -> LLMResponse: ...


PROVIDERS = Registry("llm provider")


def register_provider(name: str):
    return PROVIDERS.register(name)
