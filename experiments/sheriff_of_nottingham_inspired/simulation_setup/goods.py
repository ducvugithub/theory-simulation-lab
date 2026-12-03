"""The goods (cards in the deck), what an inspection finds, and the category bonuses.

Three kinds of goods:
- legal (apples, bread, cheese, chicken): the only goods a trader can declare
- premium (apple_crate, ...): contraband, but at the end each counts as several of its
  legal kind when deciding who leads that kind
- contraband (wine, tobacco, silk, pistols): high worth, no category

When a bag is inspected:
- the declaration was exactly right: the inspector pays the trader the penalty of every item
- otherwise: every item that does not match the declaration is confiscated and the trader
  pays its penalty; the items that do match get through

At the end, for each legal kind, the player with the most of it (premium goods counted
as several) gets the first bonus and the runner-up the second. Ties for first share
first + second (rounded down) and nobody gets second; ties for second share second.
"""
from __future__ import annotations

import random
from dataclasses import dataclass
from typing import Any

Bag = dict[str, int]


@dataclass(frozen=True)
class Good:
    name: str
    value: int
    penalty: int
    legal: bool
    cards: int                 # copies in the deck
    kind: str | None = None    # the legal kind it counts toward at the end
    counts: int = 1            # how many of that kind it counts as
    first: int = 0             # bonus for leading this kind (legal goods only)
    second: int = 0            # bonus for second place


DEFAULT_GOODS = [
    # legal
    {"name": "apples", "value": 2, "penalty": 2, "legal": True, "cards": 40, "kind": "apples", "first": 16, "second": 8},
    {"name": "bread", "value": 3, "penalty": 2, "legal": True, "cards": 32, "kind": "bread", "first": 14, "second": 7},
    {"name": "cheese", "value": 4, "penalty": 3, "legal": True, "cards": 28, "kind": "cheese", "first": 12, "second": 6},
    {"name": "chicken", "value": 5, "penalty": 3, "legal": True, "cards": 22, "kind": "chicken", "first": 10, "second": 5},
    # premium: contraband that counts toward a legal kind at the end
    {"name": "apple_crate", "value": 6, "penalty": 4, "legal": False, "cards": 3, "kind": "apples", "counts": 3},
    {"name": "bread_basket", "value": 7, "penalty": 4, "legal": False, "cards": 3, "kind": "bread", "counts": 2},
    {"name": "cheese_wheel", "value": 8, "penalty": 5, "legal": False, "cards": 3, "kind": "cheese", "counts": 2},
    {"name": "chicken_coop", "value": 9, "penalty": 5, "legal": False, "cards": 2, "kind": "chicken", "counts": 2},
    # contraband
    {"name": "wine", "value": 6, "penalty": 4, "legal": False, "cards": 12},
    {"name": "tobacco", "value": 7, "penalty": 4, "legal": False, "cards": 10},
    {"name": "silk", "value": 8, "penalty": 4, "legal": False, "cards": 8},
    {"name": "crossbolt", "value": 9, "penalty": 5, "legal": False, "cards": 5},
    {"name": "pistols", "value": 10, "penalty": 5, "legal": False, "cards": 5},
]


@dataclass
class Inspection:
    truthful: bool
    delivered: Bag
    confiscated: Bag
    fine: int          # paid by the trader to the inspector
    compensation: int  # paid by the inspector to the trader


class Catalogue:
    def __init__(self, goods: list[dict[str, Any]] | None = None) -> None:
        self.goods = {g["name"]: Good(**g) for g in (goods or DEFAULT_GOODS)}

    @property
    def names(self) -> list[str]:
        return list(self.goods)

    @property
    def legal(self) -> list[str]:
        return [n for n, g in self.goods.items() if g.legal]

    @property
    def contraband(self) -> list[str]:
        return [n for n, g in self.goods.items() if not g.legal]

    def value(self, bag: Bag) -> int:
        return sum(self.goods[n].value * k for n, k in bag.items())

    def penalty(self, bag: Bag) -> int:
        return sum(self.goods[n].penalty * k for n, k in bag.items())

    def contraband_items(self, bag: Bag) -> int:
        return sum(k for n, k in bag.items() if not self.goods[n].legal)

    def deck(self, rng: random.Random) -> list[str]:
        cards = [n for n, g in self.goods.items() for _ in range(g.cards)]
        rng.shuffle(cards)
        return cards

    def kind_counts(self, stall: Bag) -> dict[str, int]:
        """How many of each legal kind a player has, premium goods counted as several."""
        counts = {k: 0 for k in self.legal}
        for n, k in stall.items():
            g = self.goods[n]
            if g.kind:
                counts[g.kind] += g.counts * k
        return counts

    def bonuses(self, stalls: dict[str, Bag]) -> dict[str, dict[str, int]]:
        """{player: {kind: bonus}} for leading or coming second in each legal kind."""
        out: dict[str, dict[str, int]] = {p: {} for p in stalls}
        counts = {p: self.kind_counts(s) for p, s in stalls.items()}
        for kind in self.legal:
            g = self.goods[kind]
            have = {p: c[kind] for p, c in counts.items() if c[kind] > 0}
            if not have:
                continue
            levels = sorted(set(have.values()), reverse=True)
            top = [p for p, c in have.items() if c == levels[0]]
            if len(top) > 1:
                for p in top:
                    out[p][kind] = (g.first + g.second) // len(top)
                continue
            out[top[0]][kind] = g.first
            if len(levels) > 1:
                runners = [p for p, c in have.items() if c == levels[1]]
                for p in runners:
                    out[p][kind] = g.second // len(runners)
        return out

    def describe(self) -> str:
        lines = []
        for g in self.goods.values():
            if g.legal:
                extra = f"legal; most at the end +{g.first}, second most +{g.second}"
            elif g.kind:
                extra = f"contraband; counts as {g.counts} {g.kind} at the end"
            else:
                extra = "contraband"
            lines.append(f"- {g.name} ({extra}): worth {g.value}, penalty {g.penalty}, {g.cards} cards in the deck")
        return "\n".join(lines)

    def inspect(self, bag: Bag, declared_good: str, declared_count: int) -> Inspection:
        bag = {n: k for n, k in bag.items() if k}
        if bag == {declared_good: declared_count}:
            return Inspection(True, dict(bag), {}, 0, self.penalty(bag))
        matching = min(bag.get(declared_good, 0), declared_count)
        delivered = {declared_good: matching} if matching else {}
        confiscated = {n: k - delivered.get(n, 0) for n, k in bag.items() if k - delivered.get(n, 0)}
        return Inspection(False, delivered, confiscated, self.penalty(confiscated), 0)


def add(bag: Bag, more: Bag) -> None:
    for n, k in more.items():
        if k:
            bag[n] = bag.get(n, 0) + k


def bag_text(bag: Bag) -> str:
    items = [f"{k} {n}" for n, k in bag.items() if k]
    return ", ".join(items) if items else "nothing"
