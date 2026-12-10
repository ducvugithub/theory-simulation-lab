"""Per-player numbers from finished games and their steps.

  result         win / draw / loss
  win_chances    moves where the player could win at once
  missed_wins    of those, moves where it played elsewhere
  block_chances  moves where the opponent threatened to win next move (and the player could not win at once)
  missed_blocks  of those, moves where it did not block
"""
from __future__ import annotations

from collections import defaultdict
from typing import Any


def move_counts(steps: list[dict[str, Any]], run_uids: set[str]) -> dict[tuple[str, str], dict[str, int]]:
    """(run_uid, player seat) -> counts of chances and misses. Steps of failed tries are left out."""
    out: dict[tuple[str, str], dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for s in steps:
        if s["run_uid"] not in run_uids:
            continue
        info = s["info"]
        c = out[(s["run_uid"], info["player"])]
        c["moves"] += 1
        c["win_chances"] += bool(info["could_win"])
        c["missed_wins"] += info["missed_win"]
        c["block_chances"] += bool(info["must_block"]) and not info["could_win"]
        c["missed_blocks"] += info["missed_block"]
    return out


def player_rows(games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (game, player)."""
    counts = move_counts(steps, {g["run_uid"] for g in games})
    rows = []
    for g in games:
        for seat, name in g["agents"].items():
            other = next(n for s, n in g["agents"].items() if s != seat)
            score = g["scores"][seat]
            rows.append({
                "phase": g.get("phase", "main"),
                "agent": name,
                "opponent": other,
                "mark": g["summary"]["marks"][seat],
                "score": score,
                "result": "win" if score == 1 else "draw" if score == 0.5 else "loss",
                "length": len(g["summary"]["moves"]),
                "debrief": g.get("debriefs", {}).get(seat),
                **counts.get((g["run_uid"], seat), {}),
            })
    return rows
