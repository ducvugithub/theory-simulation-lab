"""The prisoner's dilemma has two actions, one tool each, named by the configured labels."""
from __future__ import annotations

from enabler import ActionBase


class Move(ActionBase):
    """Play one move this round. `code` is C or D; `label` is what the agent sees."""

    def __init__(self, code: str, label: str) -> None:
        self.code = code
        self.name = label
        self.description = f"Choose {label} for this round."
