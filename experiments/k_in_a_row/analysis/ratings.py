"""Elo for a 1v1 tournament with draws, from the scores of finished games.

Elo depends on game order, so it is the mean over 200 random orders, with the spread.
"""
from __future__ import annotations

import random
from collections import defaultdict
from statistics import mean, pstdev
from typing import Any


def elo(games: list[dict[str, Any]], k: float = 32.0, start: float = 1500.0) -> dict[str, float]:
    r: dict[str, float] = defaultdict(lambda: start)
    for g in games:
        (sa, a), (sb, b) = g["agents"].items()
        s = g["scores"][sa]  # 1, 0.5 or 0 for a
        e = 1 / (1 + 10 ** ((r[b] - r[a]) / 400))
        r[a] += k * (s - e)
        r[b] -= k * (s - e)
    return dict(r)


def elo_over_orders(games: list[dict[str, Any]], orders: int = 200, seed: int = 0) -> dict[str, tuple[float, float]]:
    """Player -> (mean Elo, sd over orders)."""
    rng = random.Random(seed)
    runs = []
    for _ in range(orders):
        order = games[:]
        rng.shuffle(order)
        runs.append(elo(order))
    players = {p for g in games for p in g["agents"].values()}
    return {p: (mean(r.get(p, 1500.0) for r in runs), pstdev(r.get(p, 1500.0) for r in runs)) for p in players}
