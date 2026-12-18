"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.wason_246.simulation_setup import strategies
from experiments.wason_246.simulation_setup.game import TwoFourSix

SITUATIONS = Registry("situation")
SITUATIONS.add("two_four_six", TwoFourSix)

AGENTS = Registry("agent")
AGENTS.add("random", strategies.RandomPlayer)
AGENTS.add("confirmer", strategies.Confirmer)    # positive tests only: the bias
AGENTS.add("eliminator", strategies.Eliminator)  # splits the remaining guesses: the ideal
