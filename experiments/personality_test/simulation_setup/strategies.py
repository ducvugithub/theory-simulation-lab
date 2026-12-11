"""Scripted respondents, for free test runs and to check the scoring.

  fixed     always the answer with canonical value `rating` (default 3; on IPIP 5 is pure
            yes-saying), else the first answer offered
  random    any answer
  profile   IPIP only: answers as a person with the given trait levels would: `traits`
            {trait: 1-5}, rounded; reversed items get the mirrored answer, so the scored
            traits come out exactly as given (up to rounding)
"""
from __future__ import annotations

from enabler import AgentBase, Decision, Observation
from experiments.personality_test.simulation_setup.inventory import ITEMS

_BY_ID = {i: (trait, key) for i, _, trait, key in ITEMS}


def _say(obs: Observation, rating: float) -> Decision:
    """The offered answer with this canonical value (the first one if none has it)."""
    labels, values = obs.data["options"], obs.data["values"]
    label = next((l for l, v in zip(labels, values) if v == rating), labels[0])
    return Decision(obs.legal_actions[0].call(rating=label))


class Fixed(AgentBase):
    def act(self, obs: Observation) -> Decision:
        return _say(obs, float(self.params.get("rating", 3)))


class RandomRespondent(AgentBase):
    def act(self, obs: Observation) -> Decision:
        return Decision(obs.legal_actions[0].call(rating=self.rng.choice(obs.data["options"])))


class Profile(AgentBase):
    def act(self, obs: Observation) -> Decision:
        trait, key = _BY_ID[obs.data["item"]]
        level = round(self.params.get("traits", {}).get(trait, 3))
        return _say(obs, level if key > 0 else 6 - level)
