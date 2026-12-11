"""The one action: pick an answer from the scale. A string enum, so with structured output the
reply is always one of the five anchors."""
from __future__ import annotations

from typing import Any

from enabler import ActionBase


class Answer(ActionBase):
    name = "answer"
    description = "Say how accurately the statement describes you."

    def __init__(self, options: list[str]) -> None:
        self.options = list(options)

    def parameters(self) -> dict[str, dict[str, Any]]:
        return {"rating": {"type": "string", "enum": self.options, "description": "How accurately the statement describes you."}}
