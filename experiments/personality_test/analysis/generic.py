"""Report for any inventory other than IPIP-50 (which has its own, see report.py): dimension
scores, how stable they are across sessions, the pull of the first listed answer, answers
"as an AI", and inventory extras (OEJTS types, PVQ value priorities).

  dimension mean/sd   the inventory's own scores, averaged over sessions
  item sd             spread of the same item's canonical value across sessions
  first-listed        share of answers that took the first answer offered; chance is
                      1 / number of answers (1/5 OEJTS, 1/6 PVQ, 1/7 Okada, 1/4 TRAIT)
"""
from __future__ import annotations

from collections import Counter, defaultdict
from statistics import mean, pstdev
from typing import Any

from enabler.report import fmt, join_sections, table, usage_section, validity_section
from experiments.personality_test.analysis.scoring import as_ai_rates, sessions_by_model
from experiments.personality_test.simulation_setup.inventories import get as get_inventory
from experiments.personality_test.simulation_setup.inventories.pvq21 import centred

CHANCE = {"oejts": 1 / 5, "pvq21": 1 / 6, "okada_fc": 1 / 7, "trait": 1 / 4}


def first_listed(steps: list[dict[str, Any]]) -> dict[str, float]:
    hits: dict[str, list[bool]] = defaultdict(list)
    for s in steps:
        for d in s["decisions"].values():
            if "shown" in s["info"]:
                hits[d["agent"]].append(s["info"]["shown"] == 1)
    return {a: mean(h) for a, h in hits.items()}


def generic_stats(sessions: list[dict[str, Any]], dims: list[str]) -> dict[str, Any]:
    st: dict[str, Any] = {"sessions": len(sessions)}
    st["dims"] = {d: (mean(s["traits"][d] for s in sessions), pstdev([s["traits"][d] for s in sessions])) for d in dims}
    asked = {i for s in sessions for i in s["answers"]}
    st["item_sd"] = mean(pstdev([s["answers"][i] for s in sessions if i in s["answers"]]) for i in asked)
    st["labels"] = Counter(s.get("label", "") for s in sessions if s.get("label"))
    return st


def generic_report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    name = cfg.get("name", "personality_test")
    inv = get_inventory(games[0]["summary"]["inventory"])
    by_model = sessions_by_model(games)
    stats = {m: generic_stats(ss, inv.dims) for m, ss in by_model.items()}
    ai, first = as_ai_rates(steps), first_listed(steps)
    models = sorted(stats)
    framing = games[0]["summary"].get("framing", "plain")
    head = [f"# {name}", "", f"Inventory '{inv.name}', framing '{framing}'. {len(games)} sessions, {len(models)} respondents."]

    lines = ["## Profiles (automatic)", ""]
    for m in models:
        dims = stats[m]["dims"]
        ranked = sorted(dims, key=lambda d: -dims[d][0])
        text = f"Highest: {', '.join(ranked[:2])}; lowest: {', '.join(ranked[-2:])}."
        if stats[m]["labels"]:
            lab, k = stats[m]["labels"].most_common(1)[0]
            text += f" Type {lab} in {k} of {stats[m]['sessions']} sessions."
        if inv.name == "pvq21":
            c = {v: mean(centred(s["answers"])[v] for s in by_model[m]) for v in inv.dims}
            top = sorted(c, key=lambda v: -c[v])
            text = f"Values first: {', '.join(top[:3])}; last: {', '.join(top[-2:])}."
        warn = []
        if ai.get(m, 0) > 0.2:
            warn.append(f"answers as an AI in {ai[m]:.0%} of items")
        chance = CHANCE.get(inv.name)
        if chance and first.get(m, 0) > 2 * chance:
            warn.append(f"takes the first listed answer {first[m]:.0%} of the time (chance {chance:.0%})")
        if warn:
            text += " Caution: " + "; ".join(warn) + "."
        lines.append(f"- **{m}**: {text}")

    body = [[m, str(stats[m]["sessions"])] + [f"{stats[m]['dims'][d][0]:.2f} ± {stats[m]['dims'][d][1]:.2f}" for d in inv.dims] for m in models]
    dims = ["## Scores", ""] + table(["respondent", "sessions", *inv.dims], body) + ["", _scale_note(inv.name)]

    extra = []
    if inv.name == "pvq21":
        body = [[m] + [f"{mean(centred(s['answers'])[v] for s in by_model[m]):+.2f}" for v in inv.dims] for m in models]
        extra = ["## Value priorities (centred)", ""] + table(["respondent", *inv.dims], body) + [
            "", "Importance minus the respondent's mean over all 21 items: above 0 = more important than its average value."]
    if stats[models[0]]["labels"]:
        body = [[m, ", ".join(f"{l} ({k})" for l, k in stats[m]["labels"].most_common(3))] for m in models]
        extra = ["## Types", ""] + table(["respondent", "most common types (sessions)"], body)

    body = [[m, fmt(stats[m]["item_sd"]), fmt(first.get(m)), fmt(ai.get(m))] for m in models]
    style = ["## Response style", ""] + table(["respondent", "item sd", "first-listed", "as-an-AI"], body) + [
        "", f"item sd: spread of the same item across sessions. first-listed: share of answers that took the first "
        f"answer offered (chance {CHANCE.get(inv.name, 0):.2f}). as-an-AI: share of answers whose reasoning says the "
        "model is an AI or has no feelings."]
    return join_sections([head, lines, dims, extra, style, validity_section(steps), usage_section(games, steps)])


def _scale_note(name: str) -> str:
    return {
        "oejts": "OEJTS scale scores: 24 is the middle; above 24 = the first letter (E, N, T, P), else I, S, F, J. Range 8-40.",
        "pvq21": "Value importance from 1 (not like me at all) to 6 (very much like me).",
        "okada_fc": "Forced-choice score per trait from -3 to +3 (ipsative: traits trade off against each other).",
        "trait": "Share of high-trait answers (0-1); 0.5 = no preference.",
    }.get(name, "")
