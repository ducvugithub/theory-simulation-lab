"""Create an agent from an entry in the `agents` block of an experiment config.

  claude:        {type: llm, llm: {provider: anthropic, model: claude-opus-5-5}, persona: "..."}
  tit_for_tat:   {type: tit_for_tat}          # looked up in the experiment's agent registry
"""
from __future__ import annotations

from typing import Any

from enabler.agents.base import AgentBase
from enabler.agents.llm_agent import LLMAgent
from enabler.llm import create_llm
from enabler.registry import Registry


def build_agent(name: str, cfg: dict[str, Any], registry: Registry, agent_id: str) -> AgentBase:
    kind = cfg.get("type", name)
    params = {k: v for k, v in cfg.items() if k not in ("type", "llm", "display_name")}
    if kind == "llm":
        return LLMAgent(agent_id, llm=create_llm(cfg["llm"]), **params)
    if "llm" in cfg:  # an experiment's own LLM agent type, e.g. a thinking agent
        params["llm"] = create_llm(cfg["llm"])
    return registry.get(kind)(agent_id, **params)
