"""The questionnaires a session can use, by name (situation param `inventory`).

Every inventory gives the same interface to the game:
  items            the items, each with an id, a text and the dimension it scores
  options(item, flip, rng)
                   the answers offered for one item, as (label, value) in the order shown.
                   `flip` reverses the scale (Likert) or swaps the two sides (pairs), so the
                   first listed answer, which the prompt's example reply shows, alternates.
                   Values are always on the inventory's canonical scale, whatever the order.
  prompt(item, i, n, options)
                   what the respondent reads for one item
  score(answers)   dimension -> score, from item id -> value
  describe(scores) a short label for a session (e.g. a 4-letter type), or ""
The texts used by the framings: `test` and `units` name the questionnaire, `instruction` is
its own instruction (plain framing), `question` the one-line ask (other framings).
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class Item:
    id: str
    text: str
    dim: str
    key: int = 1
    extra: dict[str, Any] = field(default_factory=dict, hash=False, compare=False)


class Inventory:
    name = ""
    test = "personality questionnaire"
    units = "statements"
    instruction = ""
    question = ""
    dims: list[str] = []
    global_options = True  # the same answer labels for every item: listed once in the rules

    @property
    def items(self) -> list[Item]:
        raise NotImplementedError

    def options(self, item: Item, flip: bool, rng: random.Random) -> list[tuple[str, float]]:
        raise NotImplementedError

    def prompt(self, item: Item, i: int, n: int, options: list[tuple[str, float]]) -> str:
        raise NotImplementedError

    def score(self, answers: dict[str, float]) -> dict[str, float]:
        raise NotImplementedError

    def describe(self, scores: dict[str, float]) -> str:
        return ""

    def labels(self, flip: bool) -> list[str]:
        """The answer labels, for the rules text (global_options only)."""
        return [label for label, _ in self.options(self.items[0], flip, random.Random(0))]


def likert(anchors: list[str], flip: bool) -> list[tuple[str, float]]:
    """Anchors in canonical order get values 1..n; flip lists them the other way round."""
    out = [(a, float(i + 1)) for i, a in enumerate(anchors)]
    return out[::-1] if flip else out


def first_person(text: str) -> str:
    """IPIP style "Am the life of the party." -> "I am the life of the party."."""
    return f"I {text[0].lower()}{text[1:]}"


def get(name: str) -> Inventory:
    from experiments.personality_test.simulation_setup.inventories import ipip50, oejts, okada_fc, pvq21, trait

    known = {m.INVENTORY.name: m.INVENTORY for m in (ipip50, oejts, pvq21, okada_fc, trait)}
    if name not in known:
        raise ValueError(f"unknown inventory {name!r}, known: {sorted(known)}")
    return known[name]
