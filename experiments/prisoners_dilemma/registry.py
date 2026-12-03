"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.prisoners_dilemma.simulation_setup import strategies
from experiments.prisoners_dilemma.simulation_setup.game import PrisonersDilemma

SITUATIONS = Registry("situation")
SITUATIONS.add("prisoners_dilemma", PrisonersDilemma)

AGENTS = Registry("agent")
AGENTS.add("always_cooperate", strategies.AlwaysCooperate)
AGENTS.add("always_defect", strategies.AlwaysDefect)
AGENTS.add("random", strategies.RandomStrategy)
AGENTS.add("tit_for_tat", strategies.TitForTat)
AGENTS.add("grim_trigger", strategies.GrimTrigger)
AGENTS.add("pavlov", strategies.Pavlov)
