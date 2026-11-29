"""What an agent is: it sees an observation and returns a decision.

Experiments subclass `AgentBase` for rule-based strategies. LLM agents need no
subclass: use the generic `LLMAgent`.
"""
from __future__ import annotations

import random
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from enabler.situations import ActionCall, Observation


@dataclass
class Decision:
    action: ActionCall
    reasoning: str = ""
    valid: bool = True  # False: the LLM never gave a legal action and a random one was used
    meta: dict[str, Any] = field(default_factory=dict)


class AgentBase(ABC):
    """Base for all agents. Experiments subclass it for rule-based strategies."""

    def __init__(self, agent_id: str, **params: Any) -> None:
        self.agent_id = agent_id
        self.params = params
        self.rng = random.Random()

    def setup(self, rules: str, seed: str, notes: list[str] | None = None) -> None:
        """Called once per game, before the first action.

        `notes`: this agent's debrief answers from earlier games, oldest first.
        """
        self.rng = random.Random(seed)

    @abstractmethod
    def act(self, obs: Observation) -> Decision: ...

    def debrief(self, outcome: str, question: str) -> str | None:
        """Answer a question after the game. Rule-based agents have nothing to say."""
        return None
