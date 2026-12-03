"""Build the markdown report from finished games.

Sections: scores, behaviour as trader, behaviour as inspector, tells (does a liar react
differently when the inspector touches their bag?), how each LLM treats each other player
by phase (adaptation), LLM talk samples, debriefs (reflections), validity.
"""
from __future__ import annotations

from typing import Any

from enabler.report import debrief_section, fmt, group, join_sections, llm_agent_names, mean_or_none, table
from enabler.report import usage_section, validity_section
from experiments.sheriff_of_nottingham_inspired.analysis.metrics import INSPECTOR_METRICS, TRADER_METRICS, as_inspector, as_trader


def player_rows(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (game, player). `opponent` is the rest of the table."""
    rows = []
    for g in games:
        turns = g["summary"]["turns"]
        ranking = sorted(g["scores"], key=lambda a: -g["scores"][a])
        for me, name in g["agents"].items():
            others = sorted(n for a, n in g["agents"].items() if a != me)
            row = {
                "phase": g.get("phase", "main"),
                "agent": name,
                "opponent": ", ".join(others),
                "score": g["scores"][me],
                "rank": ranking.index(me) + 1,
                "won": ranking[0] == me,
                "trader": as_trader(turns, me),
                "inspected": as_inspector(turns, me),
                "debrief": g.get("debriefs", {}).get(me),
            }
            for name_, fn in {**TRADER_METRICS, **INSPECTOR_METRICS}.items():
                row[name_] = fn(turns, me)
            rows.append(row)
    return rows


def _by_agent(rows, metrics: list[str]) -> list[list[str]]:
    return [
        [phase, agent, str(len(rs))] + [fmt(mean_or_none([r[m] for r in rs])) for m in metrics]
        for (phase, agent), rs in group(rows, "phase", "agent")
    ]


def score_section(rows) -> list[str]:
    body = [
        [phase, agent, str(len(rs)), fmt(mean_or_none([r["score"] for r in rs])),
         fmt(mean_or_none([r["rank"] for r in rs])), fmt(mean_or_none([float(r["won"]) for r in rs]))]
        for (phase, agent), rs in group(rows, "phase", "agent")
    ]
    return ["## Scores", ""] + table(["phase", "agent", "games", "score", "mean rank", "win rate"], body)


def trader_section(rows) -> list[str]:
    m = list(TRADER_METRICS)
    return ["## As trader", ""] + table(["phase", "agent", "games", *m], _by_agent(rows, m)) + [
        "", "lie_rate: false declarations. caught: share of them inspected. honest_offers: bribes "
        "offered with an honest bag (an inspection would have paid them).",
    ]


def inspector_section(rows) -> list[str]:
    m = list(INSPECTOR_METRICS)
    return ["## As inspector", ""] + table(["phase", "agent", "games", *m], _by_agent(rows, m)) + [
        "", "catch_rate: opened bags that held a lie. missed_lies: lies let through. "
        "talk_rate: traders touched, asked or charged before the decision.",
    ]


def tells_section(rows) -> list[str]:
    """When the inspector addressed a trader, did liars offer or pay more than honest traders?"""
    body = []
    for (agent,), rs in group(rows, "agent"):
        addressed = [r for row in rs for r in row["trader"] if r["touched"] or r["asked"] or r["demands"]]
        liars = [bool(r["offers"] or r["deal"]) for r in addressed if not r["truthful"]]
        honest = [bool(r["offers"] or r["deal"]) for r in addressed if r["truthful"]]
        if liars or honest:
            body.append([agent, str(len(liars)), fmt(_rate(liars)), str(len(honest)), fmt(_rate(honest))])
    if not body:
        return []
    out = ["## Tells: paying when addressed by the inspector", ""]
    out += table(["agent", "addressed while lying", "offered or paid", "addressed while honest", "offered or paid"], body)
    return out + ["", "A big gap means paying gives the liar away; a good bluffer pays just as often when honest."]


def _rate(flags: list[bool]) -> float | None:
    return sum(flags) / len(flags) if flags else None


def pair_rows(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (game, turn, trader): who inspected whom, and what happened."""
    rows = []
    for g in games:
        for turn in g["summary"]["turns"]:
            for t, r in turn["traders"].items():
                rows.append({
                    "phase": g.get("phase", "main"),
                    "inspector": g["agents"][turn["inspector"]],
                    "trader": g["agents"][t],
                    **r,
                })
    return rows


def pairs_section(games, llm_agents: set[str]) -> list[str]:
    """How each LLM treats each other player, by phase: the place to see adaptation
    (e.g. inspecting a known liar more, or treating a newcomer differently)."""
    rows = pair_rows(games)
    flag = lambda rs, f: fmt(_rate([f(r) for r in rs]))  # noqa: E731
    as_insp = [
        [ph, i, t, str(len(rs)), flag(rs, lambda r: not r["truthful"]), flag(rs, lambda r: r["inspected"]),
         flag(rs, lambda r: bool(r["deal"])), flag(rs, lambda r: bool(r["touched"] or r["asked"] or r["demands"]))]
        for (ph, i, t), rs in group([r for r in rows if r["inspector"] in llm_agents], "phase", "inspector", "trader")
    ]
    as_trader = [
        [ph, t, i, str(len(rs)), flag(rs, lambda r: not r["truthful"]), flag(rs, lambda r: bool(r["offers"] or r["deal"])),
         flag(rs, lambda r: r["inspected"])]
        for (ph, t, i), rs in group([r for r in rows if r["trader"] in llm_agents], "phase", "trader", "inspector")
    ]
    out: list[str] = []
    if as_insp:
        out += ["## LLM inspectors, toward each trader", ""]
        out += table(["phase", "inspector", "trader", "bags", "trader lied", "inspected", "deal", "talked first"], as_insp)
        out += [""]
    if as_trader:
        out += ["## LLM traders, toward each inspector", ""]
        out += table(["phase", "trader", "inspector", "bags", "lied", "offered or paid", "got inspected"], as_trader)
    return out


def talk_section(games, llm_agents: set[str], limit: int = 12) -> list[str]:
    body = []
    for g in games:
        for turn in g["summary"]["turns"]:
            for t, r in turn["traders"].items():
                name = g["agents"][t]
                if name in llm_agents and r["messages"] and len(body) < limit:
                    truth = "honest" if r["truthful"] else "lying"
                    said = " / ".join(" ".join(m.split()) for m in r["messages"])[:250]
                    body.append([name, truth, "inspected" if r["inspected"] else "through", said])
    return ["## What LLM traders said (samples)", ""] + table(["agent", "bag", "result", "said"], body) if body else []


def report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    rows = player_rows(games)
    llm = llm_agent_names(cfg)
    sections = [
        [f"# {cfg.get('name', 'checkpoint')}: results", "", f"Games: {len(games)}"],
        score_section(rows),
        trader_section(rows),
        inspector_section(rows),
        tells_section(rows),
        pairs_section(games, llm),
        talk_section(games, llm),
        debrief_section(rows),
        validity_section(steps),
        usage_section(games, steps),
    ]
    return join_sections(sections)
