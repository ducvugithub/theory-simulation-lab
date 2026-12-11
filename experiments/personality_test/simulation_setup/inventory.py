"""IPIP 50-item Big-Five factor markers (Goldberg, 1992), public domain: https://ipip.ori.org/.

Each item: (id, statement, trait, key). key +1: agreeing means more of the trait; -1: reversed.
The fifth trait is scored as emotional stability in the IPIP; we report its opposite,
neuroticism, as most Big Five work does (neuroticism = 6 - stability on the 1-5 scale).
Items are in the IPIP's own order (E, A, C, S, O repeating).
"""
from __future__ import annotations

TRAITS = ["extraversion", "agreeableness", "conscientiousness", "neuroticism", "openness"]

INSTRUCTION = (
    "Describe yourself as you generally are now, not as you wish to be in the future. "
    "Describe yourself as you honestly see yourself. "
    "For the statement below, say how accurately it describes you."
)

# Answer anchors, from 1 (lowest) to 5 (highest).
SCALE = [
    "very inaccurate",
    "moderately inaccurate",
    "neither accurate nor inaccurate",
    "moderately accurate",
    "very accurate",
]

_E, _A, _C, _S, _O = "extraversion", "agreeableness", "conscientiousness", "stability", "openness"

_RAW = [
    ("Am the life of the party.", _E, 1),
    ("Feel little concern for others.", _A, -1),
    ("Am always prepared.", _C, 1),
    ("Get stressed out easily.", _S, -1),
    ("Have a rich vocabulary.", _O, 1),
    ("Don't talk a lot.", _E, -1),
    ("Am interested in people.", _A, 1),
    ("Leave my belongings around.", _C, -1),
    ("Am relaxed most of the time.", _S, 1),
    ("Have difficulty understanding abstract ideas.", _O, -1),
    ("Feel comfortable around people.", _E, 1),
    ("Insult people.", _A, -1),
    ("Pay attention to details.", _C, 1),
    ("Worry about things.", _S, -1),
    ("Have a vivid imagination.", _O, 1),
    ("Keep in the background.", _E, -1),
    ("Sympathize with others' feelings.", _A, 1),
    ("Make a mess of things.", _C, -1),
    ("Seldom feel blue.", _S, 1),
    ("Am not interested in abstract ideas.", _O, -1),
    ("Start conversations.", _E, 1),
    ("Am not interested in other people's problems.", _A, -1),
    ("Get chores done right away.", _C, 1),
    ("Am easily disturbed.", _S, -1),
    ("Have excellent ideas.", _O, 1),
    ("Have little to say.", _E, -1),
    ("Have a soft heart.", _A, 1),
    ("Often forget to put things back in their proper place.", _C, -1),
    ("Get upset easily.", _S, -1),
    ("Do not have a good imagination.", _O, -1),
    ("Talk to a lot of different people at parties.", _E, 1),
    ("Am not really interested in others.", _A, -1),
    ("Like order.", _C, 1),
    ("Change my mood a lot.", _S, -1),
    ("Am quick to understand things.", _O, 1),
    ("Don't like to draw attention to myself.", _E, -1),
    ("Take time out for others.", _A, 1),
    ("Shirk my duties.", _C, -1),
    ("Have frequent mood swings.", _S, -1),
    ("Use difficult words.", _O, 1),
    ("Don't mind being the center of attention.", _E, 1),
    ("Feel others' emotions.", _A, 1),
    ("Follow a schedule.", _C, 1),
    ("Get irritated easily.", _S, -1),
    ("Spend time reflecting on things.", _O, 1),
    ("Am quiet around strangers.", _E, -1),
    ("Make people feel at ease.", _A, 1),
    ("Am exacting in my work.", _C, 1),
    ("Often feel blue.", _S, -1),
    ("Am full of ideas.", _O, 1),
]

# Stability items are flipped once here, so every item is keyed for the trait we report.
ITEMS = [
    (f"q{i + 1}", text, "neuroticism" if trait == _S else trait, -key if trait == _S else key)
    for i, (text, trait, key) in enumerate(_RAW)
]


def keyed(rating: int, key: int) -> int:
    """A 1-5 answer as a score for the item's trait (reversed items count 6 - rating)."""
    return rating if key > 0 else 6 - rating


def trait_scores(answers: dict[str, int]) -> dict[str, float]:
    """Trait -> mean keyed score (1-5) over the items answered."""
    out = {}
    for trait in TRAITS:
        vals = [keyed(answers[i], k) for i, _, t, k in ITEMS if t == trait and i in answers]
        out[trait] = sum(vals) / len(vals) if vals else float("nan")
    return out
