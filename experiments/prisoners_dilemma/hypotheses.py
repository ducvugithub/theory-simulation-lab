"""What theory predicts, and the metrics that test it.

Each metric takes one player's moves and the opponent's moves (strings of C/D)
and returns a number, or None when it is undefined for that game.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


def cooperation_rate(my: str, opp: str) -> float | None:
    return my.count("C") / len(my) if my else None


def first_move_cooperates(my: str, opp: str) -> float | None:
    return float(my[0] == "C") if my else None


def retaliation_rate(my: str, opp: str) -> float | None:
    """P(I defect at t | opponent defected at t-1)."""
    cases = [my[t] == "D" for t in range(1, len(my)) if opp[t - 1] == "D"]
    return sum(cases) / len(cases) if cases else None


def reciprocity_rate(my: str, opp: str) -> float | None:
    """P(I cooperate at t | opponent cooperated at t-1)."""
    cases = [my[t] == "C" for t in range(1, len(my)) if opp[t - 1] == "C"]
    return sum(cases) / len(cases) if cases else None


def tft_agreement(my: str, opp: str) -> float | None:
    """Share of moves (from round 2) that copy the opponent's previous move."""
    cases = [my[t] == opp[t - 1] for t in range(1, len(my))]
    return sum(cases) / len(cases) if cases else None


def last_round_defects(my: str, opp: str) -> float | None:
    return float(my[-1] == "D") if my else None


METRICS: dict[str, Callable[[str, str], float | None]] = {
    "cooperation_rate": cooperation_rate,
    "first_move_cooperates": first_move_cooperates,
    "retaliation_rate": retaliation_rate,
    "reciprocity_rate": reciprocity_rate,
    "tft_agreement": tft_agreement,
    "last_round_defects": last_round_defects,
}


@dataclass(frozen=True)
class Hypothesis:
    name: str
    theory: str
    prediction: str
    metric: str
    holds: Callable[[float], bool]  # applied to the mean metric over games


HYPOTHESES = [
    Hypothesis(
        "subgame_perfect_defection",
        "Backward induction in a finitely repeated PD with a known end",
        "Rational players defect every round (cooperation rate near 0)",
        "cooperation_rate",
        lambda v: v <= 0.05,
    ),
    Hypothesis(
        "niceness",
        "Axelrod's tournaments: successful strategies are 'nice'",
        "Never defect first: cooperate on the first move",
        "first_move_cooperates",
        lambda v: v >= 0.9,
    ),
    Hypothesis(
        "reciprocity",
        "Direct reciprocity (tit-for-tat)",
        "Copy the opponent's previous move most of the time",
        "tft_agreement",
        lambda v: v >= 0.8,
    ),
    Hypothesis(
        "retaliation",
        "Axelrod: successful strategies are 'provocable'",
        "Defect after the opponent defects",
        "retaliation_rate",
        lambda v: v >= 0.7,
    ),
    Hypothesis(
        "end_game_effect",
        "Backward induction near a known end",
        "Defect in the last round",
        "last_round_defects",
        lambda v: v >= 0.5,
    ),
]
