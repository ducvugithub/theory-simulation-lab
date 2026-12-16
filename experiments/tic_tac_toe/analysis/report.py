"""Build the markdown report: results and Elo, results as X and as O, head to head,
missed wins and blocks, mistakes against perfect play, game length, debriefs, LLM validity and usage."""
from __future__ import annotations

from typing import Any

from enabler.report import debrief_section, fmt, group, join_sections, table, usage_section, validity_section
from experiments.tic_tac_toe.analysis.metrics import player_rows
from experiments.tic_tac_toe.analysis.ratings import elo_over_orders


def _rate(rows, num: str, den: str) -> str:
    d = sum(r.get(den, 0) for r in rows)
    return f"{sum(r.get(num, 0) for r in rows)}/{d} ({sum(r.get(num, 0) for r in rows) / d:.0%})" if d else "-"


def _wdl(rows) -> list[str]:
    return [str(sum(r["result"] == x for r in rows)) for x in ("win", "draw", "loss")]


def results_section(rows, games) -> list[str]:
    ratings = elo_over_orders(games)
    body = []
    for (agent,), rs in sorted(group(rows, "agent"), key=lambda kv: -ratings[kv[0][0]][0]):
        x = [r for r in rs if r["mark"] == "X"]
        o = [r for r in rs if r["mark"] == "O"]
        e, sd = ratings[agent]
        body.append([agent, str(len(rs)), *_wdl(rs), fmt(sum(r["score"] for r in rs) / len(rs)),
                     "/".join(_wdl(x)) if x else "-", "/".join(_wdl(o)) if o else "-", f"{e:.0f} ± {sd:.0f}"])
    return ["## Results", ""] + table(
        ["agent", "games", "wins", "draws", "losses", "mean score", "as X (w/d/l)", "as O (w/d/l)", "Elo"], body
    ) + ["", "Elo: mean over 200 random game orders, ± its spread over orders."]


def head_to_head_section(rows) -> list[str]:
    body = [[a, b, str(len(rs)), "/".join(_wdl(rs))] for (a, b), rs in group(rows, "agent", "opponent")]
    return ["## Head to head", ""] + table(["agent", "opponent", "games", "w/d/l"], body)


def mistakes_section(rows) -> list[str]:
    body = [[a, _rate(rs, "missed_wins", "win_chances"), _rate(rs, "missed_blocks", "block_chances"),
             fmt(sum(r["length"] for r in rs) / len(rs))] for (a,), rs in group(rows, "agent")]
    return ["## One-move mistakes", ""] + table(["agent", "missed wins", "missed blocks", "mean game length"], body) + [
        "", "missed wins: could win at once but played elsewhere. missed blocks: the opponent could win "
        "next move, the player could not win at once, and did not block.",
    ]


def perfect_play_section(rows) -> list[str]:
    if not any(r.get("judged_moves") for r in rows):
        return []
    body = [[a, _rate(rs, "optimal", "judged_moves"), _rate(rs, "threw_win", "won_positions"),
             _rate(rs, "threw_draw", "drawn_positions")] for (a,), rs in group(rows, "agent")]
    return ["## Mistakes against perfect play", ""] + table(
        ["agent", "optimal moves", "threw away a won game", "turned a draw into a loss"], body) + [
        "", "Each move is judged by the result it leaves with best play from both sides from then on (minimax; "
        "3x3 only). threw away a won game: the player could force a win, and after its move could not. "
        "turned a draw into a loss: best play gave a draw, and after its move it loses against best play. "
        "This counts every mistake, also those a one-move check misses, such as allowing a double threat.",
    ]


def verify_section(rows) -> list[str]:
    if not any(r.get("checked") for r in rows):
        return []
    body = [[a, _rate(rs, "changed", "checked"), _rate(rs, "fixed", "first_mistakes"), str(sum(r.get("broke", 0) for r in rs))]
            for (a,), rs in group(rows, "agent") if any(r.get("checked") for r in rs)]
    return ["## Checking its own move", ""] + table(
        ["agent", "changed its move", "fixed a mistake", "broke a good move"], body) + [
        "", "After each move the player was asked whether the move does what its reasoning says, and could choose "
        "again (no hint about the board). A mistake here is a missed win or missed block in one move. "
        "fixed a mistake: the first move was one and the final move was not. broke a good move: the reverse.",
    ]


def report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    if not games:
        return f"# {cfg.get('name', 'tic_tac_toe')}\n\nNo finished games.\n"
    rows = player_rows(games, steps)
    p = games[0]["summary"]
    head = [f"# {cfg.get('name', 'tic_tac_toe')}", "", f"{len(games)} games on a {p['size']}x{p['size']} board, {p['k']} in a row to win."]
    return join_sections([
        head, results_section(rows, games), head_to_head_section(rows), mistakes_section(rows), perfect_play_section(rows), verify_section(rows),
        debrief_section(rows), validity_section(steps), usage_section(games, steps),
    ])
