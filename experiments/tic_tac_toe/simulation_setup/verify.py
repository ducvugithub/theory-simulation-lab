"""An LLM player that checks its own move against its own reasoning.

It moves as the normal LLM player does (reasoning, then a move). Then, in a second request in
the same chat, it sees its reasoning and move again and is asked whether the move does what the
reasoning says: keep it, or pick the move that does. The question gives no hint about the board
(no threats, no cells), so any change comes from the model's own reasoning.

The final move is played. decision.meta["verify"] keeps the first move, the final move, whether
it changed, and the check reply, so the analysis can count changes that fixed or broke a move.
"""
from __future__ import annotations

from typing import Any

from enabler.agents.base import Decision
from enabler.agents.llm_agent import LLMAgent, _reasoning_of, parse_text_call
from enabler.situations import Observation, validate_call

VERIFY = (
    "Look at your reasoning and your move above. Does the move do what your reasoning says? "
    "If it does, choose the same move again. If it does not, choose the move that does."
)


class VerifyMove(LLMAgent):
    def __init__(self, agent_id: str, llm: Any, verify: str = VERIFY, **params: Any) -> None:
        super().__init__(agent_id, llm, **params)
        self.verify = verify

    def act(self, obs: Observation) -> Decision:
        d = super().act(obs)
        if not d.valid:  # no move of its own to check
            return d
        first = d.action
        messages = [
            {"role": "user", "content": obs.text},
            {"role": "assistant", "content": f"Reasoning: {d.reasoning}\nMove: {first.name} {first.args}"},
            {"role": "user", "content": self.verify},
        ]
        resp = self.llm.complete(self.system, messages, [a.to_tool() for a in obs.legal_actions])
        call = resp.tool_calls[0] if resp.tool_calls else parse_text_call(resp.text)
        error = "no action was called" if call is None else validate_call(obs.legal_actions, call)
        if error is None:
            d.action = call
        d.meta["verify"] = {
            "first": first.to_dict(),
            "final": d.action.to_dict(),
            "changed": d.action.to_dict() != first.to_dict(),
            "reasoning": _reasoning_of(resp.text),
            "error": error,
            "model": resp.model,
            "input_tokens": resp.input_tokens,
            "output_tokens": resp.output_tokens,
            "stop_reason": resp.stop_reason,
        }
        return d
