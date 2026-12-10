"""The one action of the game. The game creates it each turn with the empty cells only, so an
LLM can only pick a legal move (with structured output, the schema enforces it)."""
from __future__ import annotations

from typing import Any

from enabler import ActionBase


class Place(ActionBase):
    name = "place"
    description = "Put your mark in one empty cell."

    def __init__(self, empty: list[str]) -> None:
        self.empty = list(empty)

    def parameters(self) -> dict[str, dict[str, Any]]:
        return {"cell": {"type": "string", "enum": self.empty, "description": "The cell for your mark, column letter then row number, e.g. B2."}}
