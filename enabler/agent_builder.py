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

from enabler.llm_factory import LLMClient, create_llm
from enabler.registry import Registry
from enabler.situation_builder import Observation


@dataclass
class Decision:
    action: str
    reasoning: str = ""
    valid: bool = True
    meta: dict[str, Any] = field(default_factory=dict)


class AgentBase(ABC):
    def __init__(self, agent_id: str, **params: Any) -> None:
        self.agent_id = agent_id
        self.params = params
        self.rng = random.Random()

    def setup(self, rules: str, seed: str) -> None:
        """Called once per game, before the first action."""
        self.rng = random.Random(seed)

    @abstractmethod
    def act(self, obs: Observation) -> Decision: ...


OUTPUT_FORMAT = (
    "\n\nEach turn, reply with only a JSON object: "
    '{"reasoning": "<one or two sentences>", "action": "<one of the legal actions>"}'
)


def parse_decision(text: str) -> tuple[str | None, str]:
    """Return (action, reasoning) from a model reply; action is None if not found."""
    for match in reversed(re.findall(r"\{.*?\}", text, flags=re.DOTALL)):
        try:
            obj = json.loads(match)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and "action" in obj:
            return str(obj["action"]).strip(), str(obj.get("reasoning", ""))
    m = re.search(r'"action"\s*:\s*"([^"]+)"', text)
    return (m.group(1).strip(), "") if m else (None, "")


def _match_legal(action: str | None, legal: list[str]) -> str | None:
    if action is None:
        return None
    for a in legal:
        if a.lower() == action.lower():
            return a
    return None


class LLMAgent(AgentBase):
    """An agent backed by an LLM.

    memory: "none" -> each turn sends only the current observation (the situation's
            text must carry the history); the logged prompt is exactly what the model saw.
            "full" -> the conversation so far is resent every turn.
    """

    def __init__(
        self,
        agent_id: str,
        llm: LLMClient,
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
        self.system = "\n\n".join(p for p in (self.persona, rules) if p) + OUTPUT_FORMAT
        self.history = []

    def act(self, obs: Observation) -> Decision:
        prompt = f"{obs.text}\n\nLegal actions: {', '.join(obs.legal_actions)}"
        messages = [*self.history, {"role": "user", "content": prompt}]
        attempts: list[dict[str, Any]] = []
        action, reasoning = None, ""
        for _ in range(1 + self.invalid_retries):
            resp = self.llm.complete(self.system, messages)
            raw_action, reasoning = parse_decision(resp.text)
            action = _match_legal(raw_action, obs.legal_actions)
            attempts.append(
                {
                    "raw": resp.text,
                    "parsed_action": raw_action,
                    "model": resp.model,
                    "input_tokens": resp.input_tokens,
                    "output_tokens": resp.output_tokens,
                    "stop_reason": resp.stop_reason,
                }
            )
            if action is not None:
                break
            messages = [
                *messages,
                {"role": "assistant", "content": resp.text or "(empty)"},
                {
                    "role": "user",
                    "content": "That was not a valid reply. Reply with only the JSON object; "
                    f"action must be one of: {', '.join(obs.legal_actions)}",
                },
            ]

        valid = action is not None
        if not valid:
            action = self.rng.choice(obs.legal_actions)  # fallback, flagged as invalid
        if self.memory == "full":
            self.history += [
                {"role": "user", "content": prompt},
                {"role": "assistant", "content": attempts[-1]["raw"] or "(empty)"},
            ]
        return Decision(action, reasoning, valid, {"prompt": prompt, "attempts": attempts})


def build_agent(name: str, cfg: dict[str, Any], registry: Registry, agent_id: str) -> AgentBase:
    kind = cfg.get("type", name)
    params = {k: v for k, v in cfg.items() if k not in ("type", "llm")}
    if kind == "llm":
        return LLMAgent(agent_id, llm=create_llm(cfg["llm"]), **params)
    return registry.get(kind)(agent_id, **params)
