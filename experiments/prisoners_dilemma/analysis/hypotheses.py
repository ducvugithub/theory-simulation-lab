"""What theory predicts, each tied to a metric from metrics.py."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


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
