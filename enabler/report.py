"""Markdown helpers and report sections every experiment can reuse.

Rows are dicts, one per (game, player), with at least: phase, agent, opponent, debrief.
"""
from __future__ import annotations

from collections import defaultdict
from statistics import mean
from typing import Any


def mean_or_none(values: list[float | None]) -> float | None:
    vals = [v for v in values if v is not None]
    return mean(vals) if vals else None


def fmt(v: float | None) -> str:
    return "-" if v is None else f"{v:.2f}"


def table(header: list[str], body: list[list[str]]) -> list[str]:
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + [
        "| " + " | ".join(r) + " |" for r in body
    ]


def group(rows: list[dict[str, Any]], *keys: str) -> list[tuple[tuple, list[dict[str, Any]]]]:
    groups: dict[tuple, list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        groups[tuple(r[k] for k in keys)].append(r)
    return sorted(groups.items(), key=lambda kv: [str(k) for k in kv[0]])


def llm_agent_names(cfg: dict[str, Any]) -> set[str]:
    return {name for name, a in cfg.get("agents", {}).items() if a.get("type") == "llm" or "llm" in a}


def debrief_section(rows: list[dict[str, Any]]) -> list[str]:
    body = [
        [r["phase"], r["agent"], r["opponent"], " ".join(r["debrief"].split())[:400]]
        for r in rows if r.get("debrief")
    ]
    return ["## Debrief answers", ""] + table(["phase", "agent", "opponent", "answer"], body) if body else []


def validity_section(steps: list[dict[str, Any]]) -> list[str]:
    counts: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for s in steps:
        for d in s["decisions"].values():
            if "attempts" in d:  # LLM decisions only
                counts[d["agent"]][1] += 1
                counts[d["agent"]][0] += 0 if d["valid"] else 1
    if not counts:
        return []
    body = [[a, str(i), str(n)] for a, (i, n) in sorted(counts.items())]
    return ["## LLM reply validity", ""] + table(["agent", "invalid", "decisions"], body)


# USD per million tokens (input, output), list prices for prompts up to 100K tokens.
# Bedrock can differ slightly. Matched by substring of the model id.
PRICES = {
    "haiku-5-5": (0.10, 0.50),
    "sonnet-5-5": (2.0, 10.0),
    "opus-5-5": (4.0, 20.0),
    "haiku-4-5": (1.0, 5.0),
}


def price_of(model: str) -> tuple[float, float] | None:
    return next((p for k, p in PRICES.items() if k in model), None)


def usage_section(games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> list[str]:
    """LLM calls, tokens and estimated cost per model: every move attempt plus the debriefs."""
    use: dict[str, list[int]] = defaultdict(lambda: [0, 0, 0])
    for s in steps:
        for d in s.get("decisions", {}).values():
            for a in d.get("attempts", []) + d.get("thinking", []):
                u = use[a.get("model", "?")]
                u[0] += 1; u[1] += a.get("input_tokens", 0); u[2] += a.get("output_tokens", 0)
    for g in games:
        for a in g.get("debrief_usage", {}).values():
            u = use[a.get("model", "?")]
            u[0] += 1; u[1] += a.get("input_tokens", 0); u[2] += a.get("output_tokens", 0)
    if not use:
        return []
    body, total = [], 0.0
    for model, (calls, tin, tout) in sorted(use.items()):
        price = price_of(model)
        cost = tin / 1e6 * price[0] + tout / 1e6 * price[1] if price else None
        total += cost or 0
        body.append([model, str(calls), f"{tin:,}", f"{tout:,}", f"${cost:.2f}" if cost is not None else "?"])
    note = [f"Estimated total: ${total:.2f} (list prices; games before usage logging miss their debriefs)."]
    return ["## LLM usage and cost", ""] + table(["model", "calls", "input tokens", "output tokens", "cost"], body) + [""] + note


def join_sections(sections: list[list[str]]) -> str:
    return "\n\n".join("\n".join(s) for s in sections if s) + "\n"
