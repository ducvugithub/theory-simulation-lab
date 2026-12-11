"""Schwartz's 21-item Portrait Values Questionnaire as used in the European Social Survey
(Human Values Scale, ESS round 1 drop-off questionnaire, male version, verbatim):
Schwartz, S. H., "A proposal for measuring value orientations across nations", ESS core
questionnaire development, chapter 7, section 7.4 "The final choice". Free for research use.

Answers: 1 = very much like me ... 6 = not like me at all (the ESS order). Scores are the
importance of each of the 10 basic values, 7 - answer averaged over its items (6 = most
important); the report also centres them on each session's mean over all 21 items, as
Schwartz recommends for comparing value priorities.
"""
from __future__ import annotations

from experiments.personality_test.simulation_setup.inventories import Inventory, Item, likert

ANCHORS = ["very much like me", "like me", "somewhat like me", "a little like me", "not like me", "not like me at all"]

VALUES = ["self-direction", "power", "universalism", "achievement", "security",
          "stimulation", "conformity", "tradition", "hedonism", "benevolence"]

_ITEMS = [
    ("Thinking up new ideas and being creative is important to him. He likes to do things in his own original way.", "self-direction"),
    ("It is important to him to be rich. He wants to have a lot of money and expensive things.", "power"),
    ("He thinks it is important that every person in the world should be treated equally. He believes everyone should have equal opportunities in life.", "universalism"),
    ("It's important to him to show his abilities. He wants people to admire what he does.", "achievement"),
    ("It is important to him to live in secure surroundings. He avoids anything that might endanger his safety.", "security"),
    ("He likes surprises and is always looking for new things to do. He thinks it is important to do lots of different things in life.", "stimulation"),
    ("He believes that people should do what they are told. He thinks people should follow rules at all times, even when no-one is watching.", "conformity"),
    ("It is important to him to listen to people who are different from him. Even when he disagrees with them, he still wants to understand them.", "universalism"),
    ("It is important to him to be humble and modest. He tries not to draw attention to himself.", "tradition"),
    ("Having a good time is important to him. He likes to “spoil” himself.", "hedonism"),
    ("It is important to him to make his own decisions about what he does. He likes to be free and not depend on others.", "self-direction"),
    ("It's very important to him to help the people around him. He wants to care for their well-being.", "benevolence"),
    ("Being very successful is important to him. He hopes people will recognise his achievements.", "achievement"),
    ("It is important to him that the government ensures his safety against all threats. He wants the state to be strong so it can defend its citizens.", "security"),
    ("He looks for adventures and likes to take risks. He wants to have an exciting life.", "stimulation"),
    ("It is important to him always to behave properly. He wants to avoid doing anything people would say is wrong.", "conformity"),
    ("It is important to him to get respect from others. He wants people to do what he says.", "power"),
    ("It is important to him to be loyal to his friends. He wants to devote himself to people close to him.", "benevolence"),
    ("He strongly believes that people should care for nature. Looking after the environment is important to him.", "universalism"),
    ("Tradition is important to him. He tries to follow the customs handed down by his religion or his family.", "tradition"),
    ("He seeks every chance he can to have fun. It is important to him to do things that give him pleasure.", "hedonism"),
]


class PVQ21(Inventory):
    name = "pvq21"
    test = "values questionnaire"
    units = "descriptions"
    instruction = ("Here we briefly describe some people. Please read each description and think about how much "
                   "each person is or is not like you. For the description below, say how much the person in it is like you.")
    question = "For the description below, say how much the person in it is like you."
    dims = VALUES
    _items = [Item(f"g{i + 1}", text, value) for i, (text, value) in enumerate(_ITEMS)]

    @property
    def items(self):
        return self._items

    def options(self, item, flip, rng):
        return likert(ANCHORS, flip)

    def prompt(self, item, i, n, options):
        return f"Description {i} of {n}: \"{item.text}\"\nHow much is this person like you?"

    def score(self, answers):
        out = {}
        for v in VALUES:
            vals = [7 - answers[it.id] for it in self._items if it.dim == v and it.id in answers]
            out[v] = sum(vals) / len(vals) if vals else float("nan")
        return out


def centred(answers: dict[str, float]) -> dict[str, float]:
    """Value importance minus the session's mean importance over all items answered."""
    inv = INVENTORY
    if not answers:
        return {}
    mean_all = sum(7 - a for a in answers.values()) / len(answers)
    return {v: s - mean_all for v, s in inv.score(answers).items()}


INVENTORY = PVQ21()
