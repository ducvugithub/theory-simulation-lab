"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.sheriff_of_nottingham_inspired.simulation_setup.game import Checkpoint
from experiments.sheriff_of_nottingham_inspired.simulation_setup.strategies import RuleBased
from experiments.sheriff_of_nottingham_inspired.simulation_setup.thinking import CheckpointThinker

SITUATIONS = Registry("situation")
SITUATIONS.add("checkpoint", Checkpoint)

AGENTS = Registry("agent")
AGENTS.add("rule_based", RuleBased)   # params: see strategies.py
AGENTS.add("thinking_llm", CheckpointThinker)   # an LLM that plans before it moves: see thinking.py
