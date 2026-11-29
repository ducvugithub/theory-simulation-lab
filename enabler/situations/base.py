"""What a situation is: its rules as code, what agents observe, how a step resolves.

An experiment subclasses `SituationBase`; numbers that tune the rules (payoffs,
rounds, ...) come from the experiment's config `params`.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from enabler.situations.actions import ActionBase, ActionCall


@dataclass
class Observation:
    text: str  # what an LLM agent reads
    legal_actions: list[ActionBase]  # given to LLM agents as tools
    data: dict[str, Any] = field(default_factory=dict)  # structured view for rule-based agents


@dataclass
class StepResult:
    rewards: dict[str, float]
    info: dict[str, Any] = field(default_factory=dict)


class SituationBase(ABC):
    def __init__(self, agent_ids: list[str], **params: Any) -> None:
        self.agent_ids = list(agent_ids)
        self.params = params

    @abstractmethod
    def reset(self, seed: int) -> None: ...

    @abstractmethod
    def rules(self, agent_id: str) -> str:
        """Static description of the situation, shown once to an agent."""

    def active_agents(self) -> list[str]:
        """Who acts this step. Default: everyone at once (simultaneous moves).

        Turn-based games return one agent. For several actions per turn, keep
        returning the same agent until it takes an end-turn action.
        """
        return list(self.agent_ids)

    @abstractmethod
    def observe(self, agent_id: str) -> Observation: ...

    @abstractmethod
    def step(self, actions: dict[str, ActionCall]) -> StepResult:
        """Apply validated actions, one per active agent."""

    @property
    @abstractmethod
    def done(self) -> bool: ...

    @abstractmethod
    def scores(self) -> dict[str, float]: ...

    def outcome(self, agent_id: str) -> str:
        """End-of-game text shown to an agent before the debrief question."""
        return f"The game is over. Final scores: {self.scores()}."

    def summary(self) -> dict[str, Any]:
        """Experiment-specific end-of-game data saved with the game record."""
        return {}
