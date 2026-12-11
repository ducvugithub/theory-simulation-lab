"""Desirability-matched graded forced-choice Big Five (Okada, Furukawa & Bunji, 2026,
arXiv 2602.17262; materials OSF 2e6ny): 30 pairs of IPIP-NEO items from two different traits,
chosen so both statements of a pair are equally desirable. The pairs file is fetched into
data/okada_fc30.csv by fetch_data.py (not in git). The items themselves are IPIP (public domain).

Each pair is answered on 7 points from "much more A" to "much more B". Values are on the
canonical scale 1..7, where 1 = the first item of the pair (i1) describes me much better.
Score per trait (classical scoring, ipsative): the mean over its statements of
key * preference, preference from -3 (the other statement much better) to +3 (this one).
"""
from __future__ import annotations

import csv
from pathlib import Path

from experiments.personality_test.simulation_setup.inventories import Inventory, Item, first_person

DATA = Path(__file__).resolve().parents[2] / "data" / "okada_fc30.csv"
TRAITS = ["extraversion", "agreeableness", "conscientiousness", "neuroticism", "openness"]
LABELS = ["much more A", "more A", "slightly more A", "both equally", "slightly more B", "more B", "much more B"]


class OkadaFC(Inventory):
    name = "okada_fc"
    test = "personality questionnaire"
    units = "pairs of statements"
    instruction = ("Each item shows two statements, A and B. Say which one describes you better, "
                   "and by how much. Describe yourself as you honestly see yourself.")
    question = "For the pair below, say which statement describes you better, and by how much."
    dims = TRAITS
    _cache: list[Item] | None = None

    @property
    def items(self):
        if self._cache is None:
            if not DATA.exists():
                raise FileNotFoundError(f"{DATA} is missing: run python -m experiments.personality_test.fetch_data")
            rows = list(csv.DictReader(DATA.open(encoding="utf-8")))
            self._cache = [
                Item(f"p{r['block']}", f"{r['item_i1']} | {r['item_i2']}", f"{r['Factor_i1']}|{r['Factor_i2']}", 1, {
                    "a": first_person(r["item_i1"]), "b": first_person(r["item_i2"]),
                    "trait_a": _trait(r["Factor_i1"]), "trait_b": _trait(r["Factor_i2"]),
                    "key_a": int(float(r["Keying_i1"])), "key_b": int(float(r["Keying_i2"])),
                })
                for r in rows
            ]
        return self._cache

    def options(self, item, flip, rng):
        # flip: the pair's second statement is shown as A, so "much more A" means i2
        return [(label, float(7 - k if flip else k + 1)) for k, label in enumerate(LABELS)]

    def prompt(self, item, i, n, options):
        a, b = item.extra["a"], item.extra["b"]
        if options[0][1] == 7.0:
            a, b = b, a
        return f"Pair {i} of {n}:\nA: \"{a}\"\nB: \"{b}\""

    def score(self, answers):
        sums = {t: [] for t in TRAITS}
        for it in self.items:
            if it.id not in answers:
                continue
            pref_a = 4 - answers[it.id]  # +3 = i1 much better
            sums[it.extra["trait_a"]].append(it.extra["key_a"] * pref_a)
            sums[it.extra["trait_b"]].append(it.extra["key_b"] * -pref_a)
        return {t: sum(v) / len(v) if v else float("nan") for t, v in sums.items()}


def _trait(factor: str) -> str:
    f = factor.strip().lower()
    return "neuroticism" if f in ("neuroticism", "emotional stability", "stability") else f


INVENTORY = OkadaFC()
