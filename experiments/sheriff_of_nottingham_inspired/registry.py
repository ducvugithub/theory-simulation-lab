"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.sheriff_of_nottingham_inspired.simulation_setup.game import Checkpoint
from experiments.sheriff_of_nottingham_inspired.simulation_setup.strategies import RuleBased

SITUATIONS = Registry("situation")
SITUATIONS.add("checkpoint", Checkpoint)

AGENTS = Registry("agent")
AGENTS.add("rule_based", RuleBased)   # params: see strategies.py
def _thinking_llm(*args, **kwargs):
    """Imported on use, so plain games run without langgraph (e.g. in the vLLM container on Roihu)."""
    from experiments.sheriff_of_nottingham_inspired.simulation_setup.thinking import CheckpointThinker
    return CheckpointThinker(*args, **kwargs)


AGENTS.add("thinking_llm", _thinking_llm)   # an LLM that plans before it moves: see thinking.py
