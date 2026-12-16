"""Per-player numbers from finished games and their steps.

  result         win / draw / loss
  win_chances    moves where the player could win at once
  missed_wins    of those, moves where it played elsewhere
  block_chances  moves where the opponent threatened to win next move (and the player could not win at once)
  missed_blocks  of those, moves where it did not block

Against perfect play (3x3 only, simulation_setup/solver.py), every move is scored by the
result it leaves with best play from both sides from then on:
  optimal        moves that kept the best result available
  won_positions  moves made where the player could force a win
  threw_win      of those, moves after which it could no longer force one
  drawn_positions moves made where best play gives a draw
  threw_draw     of those, moves after which it loses against best play
These catch every mistake, also those a one-move check misses (e.g. allowing a double threat).
"""
from __future__ import annotations

from collections import defaultdict
from typing import Any

from experiments.tic_tac_toe.simulation_setup import solver
from experiments.tic_tac_toe.simulation_setup.board import Board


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
        check = s.get("decisions", {}).get(info["player"], {}).get("verify")
        if check:  # the player checked its move (VerifyMove): was the first move a one-move mistake?
            first = check["first"]["args"].get("cell")
            first_bad = (first not in info["could_win"]) if info["could_win"] else bool(info["must_block"]) and first not in info["must_block"]
            final_bad = info["missed_win"] or info["missed_block"]
            c["checked"] += 1
            c["changed"] += check["changed"]
            c["first_mistakes"] += first_bad
            c["fixed"] += first_bad and not final_bad
            c["broke"] += final_bad and not first_bad
    return out


def perfect_play_counts(games: list[dict[str, Any]]) -> dict[tuple[str, str], dict[str, int]]:
    """(run_uid, player seat) -> moves judged against perfect play. Empty for boards over 3x3."""
    out: dict[tuple[str, str], dict[str, int]] = defaultdict(lambda: defaultdict(int))
    for g in games:
        s = g["summary"]
        board = Board(s["size"], s["k"])
        if not solver.solvable(board):
            continue
        for seat, cell in s["moves"]:
            mark = s["marks"][seat]
            before = solver.value(board, mark)
            after = solver.move_values(board, mark)[cell][0]
            c = out[(g["run_uid"], seat)]
            c["judged_moves"] += 1
            c["optimal"] += after == before
            c["won_positions"] += before == 1
            c["threw_win"] += before == 1 and after < 1
            c["drawn_positions"] += before == 0
            c["threw_draw"] += before == 0 and after < 0
            board.place(cell, mark)
    return out


def player_rows(games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (game, player)."""
    counts = move_counts(steps, {g["run_uid"] for g in games})
    perfect = perfect_play_counts(games)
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
                **perfect.get((g["run_uid"], seat), {}),
            })
    return rows
