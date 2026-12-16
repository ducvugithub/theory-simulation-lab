"""Do the two ways of getting a Myers-Briggs type agree? The type implied by a model's IPIP Big
Five answers (analysis/humans.py, per session) against the type the OEJTS gives directly. Both
columns show the most common type over sessions (ties listed together) and how many sessions gave it.

    python -m experiments.personality_test.analysis.compare_types open_models/main/ipip_nature open_models/main/oejts_nature [...pairs]

Writes results/details/TYPES.md and prints it.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from collections import Counter

from enabler.report import table
from experiments.personality_test.analysis import humans as H
from experiments.personality_test.analysis.scoring import sessions_by_model
from experiments.personality_test.analysis.generic import generic_stats
from experiments.personality_test.simulation_setup.inventory import TRAITS
from experiments.personality_test.simulation_setup.inventories import get as get_inventory

RESULTS = Path(__file__).resolve().parent.parent / "results"


def _games(folder: str) -> list[dict]:
    return [json.loads(l) for l in open(RESULTS / folder / "games.jsonl") if l.strip()]


def compare(ipip_folder: str, oejts_folder: str) -> list[str]:
    ipip = sessions_by_model(_games(ipip_folder))
    oejts = sessions_by_model(_games(oejts_folder))
    dims = get_inventory("oejts").dims
    body = []
    for m in sorted(set(ipip) & set(oejts)):
        implied = Counter(H.implied_type({t: s["traits"][t] for t in TRAITS}) for s in ipip[m])
        direct = generic_stats(oejts[m], dims)["labels"]
        a, b = _top(implied), _top(direct)
        agree = sorted(set(a[0]) & set(b[0]))
        body.append([m, _fmt(a), _fmt(b), f"yes ({', '.join(agree)})" if agree else "no"])
    return [f"## {ipip_folder} vs {oejts_folder}", ""] + table(
        ["model", "type from Big Five (sessions)", "type from OEJTS (sessions)", "same type?"], body)


def _top(c: Counter) -> tuple[list[str], int]:
    k = max(c.values())
    return sorted(t for t, n in c.items() if n == k), k


def _fmt(top: tuple[list[str], int]) -> str:
    types, k = top
    return f"{' / '.join(types)} ({k}{' each' if len(types) > 1 else ''})"


if __name__ == "__main__":
    args = sys.argv[1:]
    pairs = list(zip(args[::2], args[1::2]))
    out = ["# Myers-Briggs type: implied by the Big Five vs measured by the OEJTS", "",
           "Same 8 models. 'Type from Big Five' uses McCrae & Costa (1989): E/I from extraversion, N/S from "
           "openness, F/T from agreeableness, J/P from conscientiousness, split at the human median, per session. "
           "Each cell: the most common type over the 10 sessions (how many sessions gave it). "
           "If a model described itself consistently, both columns would show the same type.", ""]
    for a, b in pairs:
        out += compare(a, b) + [""]
    text = "\n".join(out)
    (RESULTS / "details" / "TYPES.md").write_text(text, encoding="utf-8")
    print(text)
