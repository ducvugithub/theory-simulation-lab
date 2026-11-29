"""Compute metrics per agent and check them against the hypotheses.

  python -m experiments.prisoners_dilemma.analyze [--config config.yaml]

Prints a markdown report and writes it to <storage path>/summary.md.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path
from statistics import mean
from typing import Any

from enabler import build_storage, load_config
from experiments.prisoners_dilemma.hypotheses import HYPOTHESES, METRICS

HERE = Path(__file__).parent


def player_rows(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per (game, player) with every metric."""
    rows = []
    for g in games:
        moves = g["summary"]["moves"]
        a, b = list(g["agents"])
        for me, opp in ((a, b), (b, a)):
            row = {"agent": g["agents"][me], "opponent": g["agents"][opp], "score": g["scores"][me]}
            for name, fn in METRICS.items():
                row[name] = fn(moves[me], moves[opp])
            rows.append(row)
    return rows


def _mean(values: list[float | None]) -> float | None:
    vals = [v for v in values if v is not None]
    return mean(vals) if vals else None


def _fmt(v: float | None) -> str:
    return "-" if v is None else f"{v:.2f}"


def invalid_rates(steps: list[dict[str, Any]]) -> dict[str, tuple[int, int]]:
    """agent -> (invalid decisions, total decisions), LLM agents only."""
    counts: dict[str, list[int]] = defaultdict(lambda: [0, 0])
    for s in steps:
        for d in s["decisions"].values():
            if "attempts" in d:
                counts[d["agent"]][1] += 1
                counts[d["agent"]][0] += 0 if d["valid"] else 1
    return {k: (v[0], v[1]) for k, v in counts.items()}


def report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    rows = player_rows(games)
    metric_names = list(METRICS)
    out = [f"# {cfg.get('name', 'prisoners_dilemma')}: results", "", f"Games: {len(games)}", ""]

    out += ["## Metrics by agent and opponent", ""]
    out.append("| agent | opponent | n | score | " + " | ".join(metric_names) + " |")
    out.append("|" + "---|" * (4 + len(metric_names)))
    groups: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        groups[(r["agent"], r["opponent"])].append(r)
    for (agent, opp), rs in sorted(groups.items()):
        cells = [_fmt(_mean([r[m] for r in rs])) for m in metric_names]
        out.append(f"| {agent} | {opp} | {len(rs)} | {_fmt(_mean([r['score'] for r in rs]))} | " + " | ".join(cells) + " |")

    out += ["", "## Hypotheses (mean over all games of each agent)", ""]
    out.append("| agent | hypothesis | metric | value | holds |")
    out.append("|---|---|---|---|---|")
    by_agent: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in rows:
        by_agent[r["agent"]].append(r)
    for agent, rs in sorted(by_agent.items()):
        for h in HYPOTHESES:
            v = _mean([r[h.metric] for r in rs])
            holds = "-" if v is None else ("yes" if h.holds(v) else "no")
            out.append(f"| {agent} | {h.name} | {h.metric} | {_fmt(v)} | {holds} |")

    out += ["", "Hypotheses:", ""]
    out += [f"- **{h.name}**: {h.prediction} ({h.theory})." for h in HYPOTHESES]

    invalid = invalid_rates(steps)
    if invalid:
        out += ["", "## LLM reply validity", "", "| agent | invalid | decisions |", "|---|---|---|"]
        out += [f"| {a} | {i} | {n} |" for a, (i, n) in sorted(invalid.items())]
    return "\n".join(out) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml")
    args = parser.parse_args()
    cfg = load_config(HERE / args.config)
    storage = build_storage(cfg["storage"], base_dir=HERE)
    text = report(cfg, storage.load_games(), storage.load_steps())
    (storage.path / "summary.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
