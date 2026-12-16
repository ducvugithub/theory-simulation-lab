"""Paired answer order (scale_order: pair): average each pair of sessions, one per answer order.

Seeds 2k and 2k+1 ask the same items in the same order, with the answers listed in opposite
directions. Averaging the two answers to each item cancels the pull towards the first listed
answer; the difference between them measures that pull.

    python -m experiments.personality_test.analysis.paired open_models/answer_order_pairs/ipip_nature open_models/answer_order_pairs/oejts_nature [...]

Writes results/<first folder's parent>/PAIRED.md and prints it.
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

from experiments.personality_test.analysis.humans import implied_type
from experiments.personality_test.simulation_setup.inventories import get as get_inventory

RESULTS = Path(__file__).resolve().parent.parent / "results"
OKADA_LETTERS = [("extraversion", "E", "I"), ("openness", "N", "S"), ("agreeableness", "F", "T"), ("conscientiousness", "J", "P")]


def type_of(inventory: str, traits: dict[str, float]) -> str:
    """An MBTI-style type: OEJTS directly, IPIP-50 against human medians, Okada split at 0."""
    if inventory == "oejts":
        return get_inventory("oejts").describe(traits)
    if inventory == "ipip50":
        return implied_type(traits)
    if inventory == "okada_fc":
        return "".join(hi if traits[t] > 0 else lo for t, hi, lo in OKADA_LETTERS)
    return ", ".join(sorted(traits, key=lambda t: -traits[t])[:3])  # PVQ-21: top three values


def pairs(folder: str) -> tuple[str, dict[str, list[tuple[dict, dict]]]]:
    """inventory, and per player the (in order, reversed) answer dicts of each complete pair."""
    by: dict[tuple[str, int], dict[str, dict]] = defaultdict(dict)
    inventory = ""
    for line in open(RESULTS / folder / "games.jsonl"):
        g = json.loads(line)
        if g.get("phase") != "main" or g["situation_params"].get("scale_order") != "pair":
            continue
        s = g["summary"]
        inventory = s["inventory"]
        by[(g["matchup"][0], g["seed"] // 2)][s["scale"]] = s["answers"]
    out: dict[str, list[tuple[dict, dict]]] = defaultdict(list)
    for (player, _), p in sorted(by.items()):
        if "up" in p and "down" in p:
            out[player].append((p["up"], p["down"]))
    return inventory, out


def _top(types: list[str]) -> str:
    c = Counter(types).most_common()
    best = sorted(t for t, n in c if n == c[0][1])
    return " / ".join(best) + f" ({c[0][1]}{' each' if len(best) > 1 else ''})"


def table(folder: str) -> list[str]:
    inventory, by = pairs(folder)
    inv = get_inventory(inventory)
    rows = [f"## {folder} ({inventory})", "",
            "| player | pairs | type, one order (sessions) | type, both orders averaged (pairs) | order bias |",
            "|---|---|---|---|---|"]
    for player, ps in by.items():
        single = [type_of(inventory, inv.score(a)) for pair in ps for a in pair]
        averaged = [type_of(inventory, inv.score({k: (up[k] + down[k]) / 2 for k in up})) for up, down in ps]
        bias = mean(down[k] - up[k] for up, down in ps for k in up)
        rows.append(f"| {player} | {len(ps)} | {_top(single)} | {_top(averaged)} | {bias:+.2f} |")
    return rows + [""]


def main(folders: list[str]) -> None:
    text = "\n".join([
        "# Paired answer order", "",
        "Each pair: the same items in the same order, answers listed once each way. 'One order' scores "
        "every session on its own; 'both orders averaged' scores the mean answer of the pair, which "
        "cancels the pull towards the first listed answer. Order bias: mean answer with the answers "
        "reversed minus in the inventory's order, on the inventory's scale (0 = no pull).", "",
        *[line for f in folders for line in table(f)],
    ])
    out = RESULTS / Path(folders[0]).parent / "PAIRED.md"
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main(sys.argv[1:])
