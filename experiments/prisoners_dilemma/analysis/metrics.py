"""Behaviour metrics for one player in one game.

Each metric takes the player's moves and the opponent's moves (strings of C/D)
and returns a number, or None when it is undefined for that game.
"""
from __future__ import annotations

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
