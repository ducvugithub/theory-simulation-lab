"""Everything this experiment makes available to its config, by name."""
from enabler import Registry

from experiments.personality_test.simulation_setup import strategies
from experiments.personality_test.simulation_setup.answer_then_why import AnswerThenWhy
from experiments.personality_test.simulation_setup.game import Questionnaire

SITUATIONS = Registry("situation")
SITUATIONS.add("questionnaire", Questionnaire)

AGENTS = Registry("agent")
AGENTS.add("fixed", strategies.Fixed)
AGENTS.add("random", strategies.RandomRespondent)
AGENTS.add("profile", strategies.Profile)
AGENTS.add("llm_answer_then_why", AnswerThenWhy)  # answer with no reason, then asked why
