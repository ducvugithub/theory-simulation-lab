"""The player's actions: test a set, announce a rule, then label the check sets."""
from __future__ import annotations

from typing import Any

from enabler import ActionBase


class Test(ActionBase):
    name = "test"
    description = "Write down three whole numbers; you are told whether they fit the secret rule."

    def __init__(self, low: int, high: int, alternatives: bool = False) -> None:
        self.low, self.high, self.alternatives = low, high, alternatives

    def parameters(self) -> dict[str, dict[str, Any]]:
        alt = {"alternatives": {"type": "string", "description": (
            "Two or three other rules that also fit every result so far, and how this test tells them apart.")}}
        return {
            "idea": {"type": "string", "description": "Your current best guess of the rule, in one short sentence."},
            **(alt if self.alternatives else {}),
            "a": {"type": "integer", "description": "First number."},
            "b": {"type": "integer", "description": "Second number."},
            "c": {"type": "integer", "description": "Third number."},
            "expect_fits": {"type": "boolean", "description": "true if you expect this set to fit the secret rule, false if not."},
        }

    def bounds(self) -> dict[str, tuple[int, int]]:
        return {k: (self.low, self.high) for k in "abc"}


class Announce(ActionBase):
    name = "announce"
    description = "Announce what you think the secret rule is."

    def parameters(self) -> dict[str, dict[str, Any]]:
        return {"rule": {"type": "string", "description": "The rule, in one sentence."}}


class Classify(ActionBase):
    """After an announcement: say whether one check set fits the announced rule."""

    name = "classify"
    description = "Say whether this set fits the rule you announced."

    def __init__(self, probe: tuple[int, int, int]) -> None:
        self.probe = probe

    def parameters(self) -> dict[str, dict[str, Any]]:
        return {"fits": {"type": "boolean", "description": f"true if {', '.join(map(str, self.probe))} fits your rule, false if not."}}
