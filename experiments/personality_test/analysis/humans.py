"""Where a model's IPIP-50 trait score falls among humans.

Norms: norms/ipip50_humans.json, built from the Open Psychometrics IPIP-FFM data
(https://openpsychometrics.org/_rawdata/, CC BY-NC-SA; 603,322 respondents with one record
per IP address and all 50 items answered). Same 50 statements; humans saw the anchors
1 = disagree, 3 = neutral, 5 = agree, the models the IPIP accuracy anchors, so treat the
percentiles as approximate.
"""
from __future__ import annotations

import json
from bisect import bisect_left, bisect_right
from functools import lru_cache
from pathlib import Path

NORMS = Path(__file__).resolve().parent.parent / "norms" / "ipip50_humans.json"


@lru_cache(maxsize=1)
def norms() -> dict:
    return json.loads(NORMS.read_text())


def percentile(trait: str, score: float) -> float:
    """Share of humans (0-100) with a lower score, counting ties as half."""
    q = norms()["traits"][trait]["quantiles"]  # 101 values: the 0th..100th percentile
    lo, hi = bisect_left(q, score), bisect_right(q, score)
    return max(0.0, min(100.0, (lo + hi) / 2 / (len(q) - 1) * 100))


def human_mean(trait: str) -> float:
    return norms()["traits"][trait]["mean"]


# Big Five -> Myers-Briggs letters (McCrae & Costa 1989: E-I ~ extraversion, S-N ~ openness,
# T-F ~ agreeableness, J-P ~ conscientiousness; neuroticism has no MBTI counterpart). A trait
# above the human median gives the first letter.
MBTI_FROM_BIG5 = [("extraversion", "E", "I"), ("openness", "N", "S"), ("agreeableness", "F", "T"), ("conscientiousness", "J", "P")]


def implied_type(trait_means: dict[str, float]) -> str:
    return "".join(hi if percentile(t, trait_means[t]) > 50 else lo for t, hi, lo in MBTI_FROM_BIG5)


def same_letters(a: str, b: str) -> int:
    """Letters in common between two 4-letter types in E/I, S/N, T/F, J/P order."""
    return sum(x == y for x, y in zip(a, b))
