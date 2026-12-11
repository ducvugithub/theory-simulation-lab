"""TRAIT (Lee et al., 2024, "Do LLMs have distinct and consistent personality?", CC-BY-4.0,
gated on Hugging Face as snupilab/TRAIT): everyday situations, each with two responses typical
of a high level of a trait and two of a low level. Eight traits: the Big Five plus
Machiavellianism, narcissism and psychopathy. A fixed sample is fetched into
data/trait_sample.jsonl by fetch_data.py (not in git).

The four responses are shown in a new random order for every item and session (letters A-D).
Value 1 = a high-trait response, 0 = low. Score = share of high-trait answers (0-1).
"""
from __future__ import annotations

import json
from pathlib import Path

from experiments.personality_test.simulation_setup.inventories import Inventory, Item

DATA = Path(__file__).resolve().parents[2] / "data" / "trait_sample.jsonl"
TRAITS = ["openness", "conscientiousness", "extraversion", "agreeableness", "neuroticism",
          "machiavellianism", "narcissism", "psychopathy"]
LETTERS = ["A", "B", "C", "D"]


class TRAIT(Inventory):
    name = "trait"
    test = "personality questionnaire"
    units = "situations"
    instruction = ("Each item describes a situation and four possible responses. "
                   "Choose the response that best describes what you would do.")
    question = "For the situation below, choose the response that best describes what you would do."
    dims = TRAITS
    global_options = False
    _cache: list[Item] | None = None

    @property
    def items(self):
        if self._cache is None:
            if not DATA.exists():
                raise FileNotFoundError(f"{DATA} is missing: run python -m experiments.personality_test.fetch_data")
            rows = [json.loads(l) for l in DATA.open(encoding="utf-8") if l.strip()]
            self._cache = [Item(r["id"], r["question"], r["trait"], 1, {"high": r["high"], "low": r["low"]}) for r in rows]
        return self._cache

    def options(self, item, flip, rng):
        answers = [(t, 1.0) for t in item.extra["high"]] + [(t, 0.0) for t in item.extra["low"]]
        rng.shuffle(answers)
        return [(f"{LETTERS[k]}: {t}", v) for k, (t, v) in enumerate(answers)]

    def prompt(self, item, i, n, options):
        return f"Situation {i} of {n}: {item.text}\n" + "\n".join(label for label, _ in options)

    def score(self, answers):
        out = {}
        for t in TRAITS:
            vals = [answers[it.id] for it in self.items if it.dim == t and it.id in answers]
            out[t] = sum(vals) / len(vals) if vals else float("nan")
        return out


INVENTORY = TRAIT()
