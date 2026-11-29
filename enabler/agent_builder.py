"""Agents and the builder that creates them from config.

Config entries look like:
  claude:        {type: llm, llm: {provider: anthropic, model: claude-opus-5-5}, persona: "..."}
  tit_for_tat:   {type: tit_for_tat}          # looked up in the experiment's agent registry
"""
from __future__ import annotations

import json
import random
import re
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any

from enabler.actions import ActionCall, validate_call
from enabler.llm_factory import LLMClientBase, create_llm
from enabler.registry import Registry
from enabler.situation_builder import Observation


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

    def setup(self, rules: str, seed: str) -> None:
        """Called once per game, before the first action."""
        self.rng = random.Random(seed)

    @abstractmethod
    def act(self, obs: Observation) -> Decision: ...


INSTRUCTIONS = (
    "\n\nOn each turn, briefly state your reasoning in one or two sentences, "
    "then call exactly one of the available action tools."
)


def parse_text_call(text: str) -> ActionCall | None:
    """Fallback for models without tool calling: {"action": name, "args": {...}} in text."""
    for match in reversed(re.findall(r"\{.*\}", text, flags=re.DOTALL)):
        try:
            obj = json.loads(match)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and "action" in obj:
            args = obj.get("args") or {}
            return ActionCall(str(obj["action"]).strip(), args if isinstance(args, dict) else {})
    return None


class LLMAgent(AgentBase):
    """Generic LLM agent: the legal actions become tools, the observation is the prompt.

    memory: "none" -> each turn sends only the current observation (the situation's
            text must carry the history); the logged prompt is exactly what the model saw.
            "full" -> earlier turns are resent every turn.
    """

    def __init__(
        self,
        agent_id: str,
        llm: LLMClientBase,
        persona: str = "",
        memory: str = "none",
        invalid_retries: int = 1,
        **params: Any,
    ) -> None:
        super().__init__(agent_id, **params)
        if memory not in ("none", "full"):
            raise ValueError(f"memory must be 'none' or 'full', got {memory!r}")
        self.llm = llm
        self.persona = persona
        self.memory = memory
        self.invalid_retries = invalid_retries
        self.system = ""
        self.history: list[dict[str, Any]] = []

    def setup(self, rules: str, seed: str) -> None:
        super().setup(rules, seed)
        self.system = "\n\n".join(p for p in (self.persona, rules) if p) + INSTRUCTIONS
        self.history = []

    def act(self, obs: Observation) -> Decision:
        tools = [a.to_tool() for a in obs.legal_actions]
        prompt = obs.text
        messages = [*self.history, {"role": "user", "content": prompt}]
        attempts: list[dict[str, Any]] = []
        call: ActionCall | None = None
        reasoning = ""
        for _ in range(1 + self.invalid_retries):
            resp = self.llm.complete(self.system, messages, tools)
            reasoning = resp.text.strip()
            call = resp.tool_calls[0] if resp.tool_calls else parse_text_call(resp.text)
            error = "no action was called" if call is None else validate_call(obs.legal_actions, call)
            attempts.append(
                {
                    "text": resp.text,
                    "call": call.to_dict() if call else None,
                    "error": error,
                    "model": resp.model,
                    "input_tokens": resp.input_tokens,
                    "output_tokens": resp.output_tokens,
                    "stop_reason": resp.stop_reason,
                }
            )
            if error is None:
                break
            # Retry in plain text so it works the same on every provider.
            messages = [
                *messages,
                {"role": "assistant", "content": _describe(resp.text, call)},
                {"role": "user", "content": f"That was not valid: {error}. Call exactly one available action tool."},
            ]
            call = None

        valid = call is not None
        if call is None:
            call = self.rng.choice(obs.legal_actions).random_call(self.rng)
        if self.memory == "full":
            self.history += [
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": _describe(reasoning, call)},
            ]
        return Decision(call, reasoning, valid, {"prompt": prompt, "attempts": attempts})


def _describe(text: str, call: ActionCall | None) -> str:
    parts = [text.strip()] if text.strip() else []
    if call is not None:
        parts.append(f"[called {call.name} {json.dumps(call.args)}]")
    return "\n".join(parts) or "(no reply)"


def build_agent(name: str, cfg: dict[str, Any], registry: Registry, agent_id: str) -> AgentBase:
    kind = cfg.get("type", name)
    params = {k: v for k, v in cfg.items() if k not in ("type", "llm")}
    if kind == "llm":
        return LLMAgent(agent_id, llm=create_llm(cfg["llm"]), **params)
    return registry.get(kind)(agent_id, **params)
