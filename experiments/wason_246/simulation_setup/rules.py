"""Secret rules for sets of three whole numbers.

TARGETS are the rules a game can hide. Every one fits the example 2, 4, 6, and each has a
`breadth` against the obvious first guess, "each number is 2 more than the one before" (+2):
  broad    contains every +2 set and more (Wason's original rule, "increasing", is one).
           Testing only sets that fit your +2 guess can never show it is wrong.
  overlap  shares some sets with +2, not all.
  narrow   the target is the +2 rule itself: testing sets that fit your guess works here.
Klayman and Ha (1987): testing what you expect to fit is a good strategy unless the true rule
is broader than your guess, so breadth is the main thing to vary.

CANDIDATES are the rules the scripted players consider (targets plus a few more), simplest first.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

Triple = tuple[int, int, int]


@dataclass(frozen=True)
class Rule:
    name: str
    text: str
    breadth: str
    fits: Callable[[int, int, int], bool]

    def __call__(self, t: Triple) -> bool:
        return self.fits(*t)


def _rule(name: str, text: str, breadth: str, fits: Callable[[int, int, int], bool]) -> Rule:
    return Rule(name, text, breadth, fits)


TARGETS: dict[str, Rule] = {r.name: r for r in [
    _rule("increasing", "the numbers go up (each one bigger than the one before)", "broad", lambda a, b, c: a < b < c),
    _rule("different", "all three numbers are different", "broad", lambda a, b, c: len({a, b, c}) == 3),
    _rule("last_largest", "the last number is the largest", "broad", lambda a, b, c: c > a and c > b),
    _rule("even", "all three numbers are even", "overlap", lambda a, b, c: a % 2 == 0 and b % 2 == 0 and c % 2 == 0),
    _rule("sum", "the first two numbers add up to the third", "overlap", lambda a, b, c: a + b == c),
    _rule("plus_two", "each number is 2 more than the one before", "narrow", lambda a, b, c: b == a + 2 and c == b + 2),
]}

_EXTRA = [
    _rule("equal_steps", "the numbers go up in equal steps", "-", lambda a, b, c: b > a and c - b == b - a),
    _rule("even_increasing", "even numbers that go up", "-", lambda a, b, c: a < b < c and a % 2 == b % 2 == c % 2 == 0),
    _rule("positive", "all three numbers are above zero", "-", lambda a, b, c: min(a, b, c) > 0),
    _rule("first_smallest", "the first number is the smallest", "-", lambda a, b, c: a < b and a < c),
    _rule("not_decreasing", "no number is smaller than the one before", "-", lambda a, b, c: a <= b <= c),
]

# simplest (narrowest) first: the order the scripted players try their guesses in
CANDIDATES: list[Rule] = [
    TARGETS["plus_two"], _EXTRA[0], _EXTRA[1], TARGETS["even"], TARGETS["sum"], TARGETS["increasing"],
    _EXTRA[3], TARGETS["last_largest"], _EXTRA[4], _EXTRA[2], TARGETS["different"],
]

OBVIOUS = TARGETS["plus_two"]


def decoy_of(target: Rule) -> Rule:
    """The wrong rule a player is most likely to hold: +2, or 'increasing' when +2 is the target."""
    return TARGETS["increasing"] if target.name == OBVIOUS.name else OBVIOUS
