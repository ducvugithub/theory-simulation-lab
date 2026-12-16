"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.tic_tac_toe.simulation_setup import strategies
from experiments.tic_tac_toe.simulation_setup.game import TicTacToe
from experiments.tic_tac_toe.simulation_setup.verify import VerifyMove

SITUATIONS = Registry("situation")
SITUATIONS.add("tic_tac_toe", TicTacToe)

AGENTS = Registry("agent")
AGENTS.add("random", strategies.RandomPlayer)
AGENTS.add("greedy", strategies.Greedy)
AGENTS.add("minimax", strategies.Minimax)  # alpha-beta; max_depth: none = perfect play (3x3)
AGENTS.add("llm_verify", VerifyMove)  # LLM that checks its move against its own reasoning
