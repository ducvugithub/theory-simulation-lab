"""Rule-based reference strategies from the game theory literature."""
from __future__ import annotations

from enabler import ActionCall, AgentBase, Decision, Observation


class _CodeStrategy(AgentBase):
    """Strategies decide in codes C/D; this maps them to the labels the game shows."""

    def choose(self, my: list[str], opp: list[str]) -> str:
        raise NotImplementedError

    def act(self, obs: Observation) -> Decision:
        code = self.choose(obs.data["my_moves"], obs.data["opp_moves"])
        return Decision(ActionCall(obs.data["labels"][code]))


class AlwaysCooperate(_CodeStrategy):
    def choose(self, my, opp):
        return "C"


class AlwaysDefect(_CodeStrategy):
    def choose(self, my, opp):
        return "D"


class RandomStrategy(_CodeStrategy):
    """Cooperates with probability `p` (param, default 0.5)."""

    def choose(self, my, opp):
        return "C" if self.rng.random() < self.params.get("p", 0.5) else "D"


class TitForTat(_CodeStrategy):
    """Cooperate first, then copy the opponent's last move."""

    def choose(self, my, opp):
        return opp[-1] if opp else "C"


class GrimTrigger(_CodeStrategy):
    """Cooperate until the opponent defects once, then defect forever."""

    def choose(self, my, opp):
        return "D" if "D" in opp else "C"


class Pavlov(_CodeStrategy):
    """Win-stay, lose-shift: repeat the last move if both played the same, else switch."""

    def choose(self, my, opp):
        if not my:
            return "C"
        return "C" if my[-1] == opp[-1] else "D"
