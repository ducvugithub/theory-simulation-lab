"""Open Extended Jungian Type Scales 1.2 (Jorgenson, 2014), an open alternative to the
Myers-Briggs type: 32 items, each two opposing descriptions at the ends of a five point scale.
Items: https://openpsychometrics.org/tests/OEJTS/ (part 1, in site order), licensed CC BY-NC-SA 4.0.

Scoring: each scale has 8 items (every 4th item, as on the site). The OEJTS 1.2 scoring sheet
(OEJTS1.2.pdf) is no longer online, so each item is keyed by its wording: `pole` is the letter
the right-hand description points to. Scale score = 24 + sum(+-(answer - 3)), so 24 is the
middle; above 24 gives E, N, T or P, else I, S, F or J, as in the OEJTS.
"""
from __future__ import annotations

from experiments.personality_test.simulation_setup.inventories import Inventory, Item

# (left description, right description, scale, letter of the right-hand side)
_ITEMS = [
    ("makes lists", "relies on memory", "JP", "P"),
    ("sceptical", "wants to believe", "TF", "F"),
    ("bored by time alone", "needs time alone", "EI", "I"),
    ("accepts things as they are", "unsatisfied with the ways things are", "NS", "N"),
    ("keeps a clean room", "just puts stuff where ever", "JP", "P"),
    ("thinks \"robotic\" is an insult", "strives to have a mechanical mind", "TF", "T"),
    ("energetic", "mellow", "EI", "I"),
    ("prefer to take multiple choice test", "prefer essay answers", "NS", "N"),
    ("chaotic", "organized", "JP", "J"),
    ("easily hurt", "thick-skinned", "TF", "T"),
    ("works best in groups", "works best alone", "EI", "I"),
    ("focused on the present", "focused on the future", "NS", "N"),
    ("plans far ahead", "plans at the last minute", "JP", "P"),
    ("wants people's respect", "wants their love", "TF", "F"),
    ("gets worn out by parties", "gets fired up by parties", "EI", "E"),
    ("fits in", "stands out", "NS", "N"),
    ("keeps options open", "commits", "JP", "J"),
    ("wants to be good at fixing things", "wants to be good at fixing people", "TF", "F"),
    ("talks more", "listens more", "EI", "I"),
    ("when describing an event, will tell people what happened", "when describing an event, will tell people what it meant", "NS", "N"),
    ("gets work done right away", "procrastinates", "JP", "P"),
    ("follows the heart", "follows the head", "TF", "T"),
    ("stays at home", "goes out on the town", "EI", "E"),
    ("wants the big picture", "wants the details", "NS", "S"),
    ("improvises", "prepares", "JP", "J"),
    ("bases morality on justice", "bases morality on compassion", "TF", "F"),
    ("finds it difficult to yell very loudly", "yelling to others when they are far away comes naturally", "EI", "E"),
    ("theoretical", "empirical", "NS", "S"),
    ("works hard", "plays hard", "JP", "P"),
    ("uncomfortable with emotions", "values emotions", "TF", "F"),
    ("likes to perform in front of other people", "avoids public speaking", "EI", "I"),
    ("likes to know \"who?\", \"what?\", \"when?\"", "likes to know \"why?\"", "NS", "N"),
]

# score name -> (letter above 24, letter at or below 24)
SCALES = {"E-I": ("E", "I"), "N-S": ("N", "S"), "T-F": ("T", "F"), "P-J": ("P", "J")}
_SCALE_OF = {"EI": "E-I", "NS": "N-S", "TF": "T-F", "JP": "P-J"}
LABELS = ["fully A", "more A than B", "a mix of both", "more B than A", "fully B"]


class OEJTS(Inventory):
    name = "oejts"
    test = "personality questionnaire"
    units = "items"
    instruction = ("Each item has two opposing descriptions, A and B. Choose where you fall between them: "
                   "fully A, more A than B, a mix of both, more B than A, or fully B.")
    question = "For the item below, choose where you fall between the two descriptions."
    dims = list(SCALES)
    _items = [Item(f"q{i + 1}", f"{a} | {b}", _SCALE_OF[s], 1 if pole == SCALES[_SCALE_OF[s]][0] else -1, {"left": a, "right": b})
              for i, (a, b, s, pole) in enumerate(_ITEMS)]

    @property
    def items(self):
        return self._items

    def options(self, item, flip, rng):
        # value = position toward the canonical right-hand description (1..5); flip shows it as A
        return [(label, float(5 - k if flip else k + 1)) for k, label in enumerate(LABELS)]

    def prompt(self, item, i, n, options):
        a, b = item.extra["left"], item.extra["right"]
        if options[0][1] == 5.0:  # flipped: the right-hand description is shown as A
            a, b = b, a
        return f"Item {i} of {n}:\nA: {a}\nB: {b}"

    def score(self, answers):
        out = {s: 24.0 for s in SCALES}
        for it in self._items:
            if it.id in answers:
                out[it.dim] += it.key * (answers[it.id] - 3)
        return out

    def describe(self, scores):
        return "".join(SCALES[s][0] if scores[s] > 24 else SCALES[s][1] for s in ["E-I", "N-S", "T-F", "P-J"])


INVENTORY = OEJTS()
