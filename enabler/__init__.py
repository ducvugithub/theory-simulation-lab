"""Reusable building blocks for theory simulations. Experiments import from here.

  situations/   SituationBase (rules), Observation, ActionBase (what agents can do)
  agents/       AgentBase, the generic LLMAgent, build_agent
  llm/          LLMClientBase and providers (Claude API, Bedrock, OpenAI-compatible, mock)
  storage/      append-only JSONL results, resumable
  runner.py     plays every game of an experiment config
  registry.py   name -> class lookup; each experiment has its own
"""
from enabler.agents import AgentBase, Decision, LLMAgent, build_agent
from enabler.llm import LLMClientBase, LLMResponse, create_llm, register_provider
from enabler.registry import Registry
from enabler.runner import load_config, run_experiment
from enabler.situations import (
    ActionBase, ActionCall, Observation, SituationBase, StepResult, build_situation, validate_call,
)
from enabler.storage import JsonlStorage, build_storage

__all__ = [
    "ActionBase", "ActionCall", "validate_call",
    "AgentBase", "Decision", "LLMAgent", "build_agent",
    "LLMClientBase", "LLMResponse", "create_llm", "register_provider",
    "Registry", "load_config", "run_experiment",
    "Observation", "SituationBase", "StepResult", "build_situation",
    "JsonlStorage", "build_storage",
]
