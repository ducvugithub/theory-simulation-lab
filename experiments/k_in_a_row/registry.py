"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.k_in_a_row.simulation_setup import strategies
from experiments.k_in_a_row.simulation_setup.game import KInARow

SITUATIONS = Registry("situation")
SITUATIONS.add("k_in_a_row", KInARow)

AGENTS = Registry("agent")
AGENTS.add("random", strategies.RandomPlayer)
AGENTS.add("greedy", strategies.Greedy)
AGENTS.add("minimax", strategies.Minimax)  # alpha-beta; max_depth: none = perfect play (3x3)
