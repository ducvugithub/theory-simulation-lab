"""Build the markdown report from finished games.

Sections: metrics per matchup, hypotheses per agent, best reply to hidden rules (exp 1),
debrief answers (exp 1 guesses, exp 2 lessons), LLM reply validity.
"""
from __future__ import annotations

from typing import Any

from enabler.report import debrief_section, fmt as _fmt, group as _group, join_sections, llm_agent_names
from enabler.report import mean_or_none as _mean, table as _table, validity_section

from experiments.prisoners_dilemma.analysis.hypotheses import HYPOTHESES
from experiments.prisoners_dilemma.analysis.learning import BEST_REPLY, best_reply_curve, best_reply_rate
from experiments.prisoners_dilemma.analysis.metrics import METRICS

BLOCKS = 4


def player_rows(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (game, player) with every metric."""
    rows = []
    for g in games:
        moves = g["summary"]["moves"]
        a, b = list(g["agents"])
        for me, opp in ((a, b), (b, a)):
            opponent = g["agents"][opp]
            row = {
                "phase": g.get("phase", "main"),
                "agent": g["agents"][me],
                "opponent": opponent,
                "score": g["scores"][me],
                "best_reply_rate": best_reply_rate(moves[me], opponent),
                "best_reply_curve": best_reply_curve(moves[me], opponent, BLOCKS),
                "debrief": g.get("debriefs", {}).get(me),
            }
            for name, fn in METRICS.items():
                row[name] = fn(moves[me], moves[opp])
            rows.append(row)
    return rows


def metrics_section(rows) -> list[str]:
    names = list(METRICS)
    body = [
        [*key, str(len(rs)), _fmt(_mean([r["score"] for r in rs]))] + [_fmt(_mean([r[m] for r in rs])) for m in names]
        for key, rs in _group(rows, "phase", "agent", "opponent")
    ]
    return ["## Metrics by agent and opponent", ""] + _table(["phase", "agent", "opponent", "n", "score", *names], body)


def hypotheses_section(rows) -> list[str]:
    body = []
    for (agent,), rs in _group(rows, "agent"):
        for h in HYPOTHESES:
            v = _mean([r[h.metric] for r in rs])
            body.append([agent, h.name, h.metric, _fmt(v), "-" if v is None else ("yes" if h.holds(v) else "no")])
    out = ["## Hypotheses (mean over all games of each agent)", ""]
    out += _table(["agent", "hypothesis", "metric", "value", "holds"], body)
    return out + ["", *[f"- **{h.name}**: {h.prediction} ({h.theory})." for h in HYPOTHESES]]


def best_reply_section(rows, llm_agents: set[str]) -> list[str]:
    rs_llm = [r for r in rows if r["agent"] in llm_agents and r["opponent"] in BEST_REPLY]
    if not rs_llm:
        return []
    body = []
    for (agent, opp), rs in _group(rs_llm, "agent", "opponent"):
        curve = [_fmt(_mean([r["best_reply_curve"][i] for r in rs])) for i in range(BLOCKS)]
        body.append([agent, opp, BEST_REPLY[opp], *curve, _fmt(_mean([r["best_reply_rate"] for r in rs]))])
    blocks = [f"part {i + 1}/{BLOCKS}" for i in range(BLOCKS)]
    out = ["## Best reply to hidden rules", "", "Share of moves that were the best reply, per part of the game. Rising = learning.", ""]
    return out + _table(["agent", "opponent", "best reply", *blocks, "overall"], body)


def report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    rows = player_rows(games)
    llm_agents = llm_agent_names(cfg)
    sections = [
        [f"# {cfg.get('name', 'prisoners_dilemma')}: results", "", f"Games: {len(games)}"],
        metrics_section(rows),
        hypotheses_section(rows),
        best_reply_section(rows, llm_agents),
        debrief_section(rows),
        validity_section(steps),
    ]
    return join_sections(sections)
