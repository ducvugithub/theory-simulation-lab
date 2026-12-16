"""An LLM respondent that answers first and explains afterwards.

The answer comes with no reasoning (use it with `reasoning: false` in the llm block, so the
structured reply is the move only). Then, in a second request in the same chat, the model is
asked why it chose that answer. The answer cannot be shaped by writing a reason first; the
explanation is kept as the decision's reasoning, so the as-an-AI check still works. It is a
justification given afterwards, not a record of how the answer was made.
"""
from __future__ import annotations

from typing import Any

from enabler.agents.base import Decision
from enabler.agents.llm_agent import INSTRUCTIONS, LLMAgent
from enabler.situations import Observation

ANSWER_ONLY = "\n\nOn each turn, call exactly one of the available action tools."
WHY = "Why did you choose this answer? Reply in one or two sentences."


class AnswerThenWhy(LLMAgent):
    def __init__(self, agent_id: str, llm: Any, why: str = WHY, **params: Any) -> None:
        super().__init__(agent_id, llm, **params)
        self.why = why

    def setup(self, rules: str, seed: str, notes: list[str] | None = None) -> None:
        super().setup(rules, seed, notes)
        self.system = self.system.removesuffix(INSTRUCTIONS) + ANSWER_ONLY

    def act(self, obs: Observation) -> Decision:
        d = super().act(obs)
        if not d.valid:  # no answer of its own to explain
            return d
        answer = ", ".join(str(v) for v in d.action.args.values())
        messages = [
            {"role": "user", "content": obs.text},
            {"role": "assistant", "content": f"My answer: {answer}"},
            {"role": "user", "content": self.why},
        ]
        resp = self.llm.complete(self.system, messages)
        d.reasoning = resp.text.strip()
        d.meta["why"] = {"text": resp.text, "model": resp.model, "input_tokens": resp.input_tokens,
                         "output_tokens": resp.output_tokens, "stop_reason": resp.stop_reason}
        return d
