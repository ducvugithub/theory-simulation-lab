"""Numbers per model from finished sessions: trait profile, consistency, response style, and a
rule-based written profile. No LLM judge: everything is arithmetic on the answers.

A session = one model answering all items once (one seed: item order and scale direction).

  trait mean / sd     keyed trait score (1-5) averaged over sessions, and its spread
  keying gap          per trait and session: keyed mean of the forward items minus keyed mean
                      of the reversed items (both should say the same thing about the trait).
                      Shown as the mean absolute gap; 0 = coherent, above 1 = the model answers
                      the wording, not the trait. (Cronbach's alpha needs different respondents,
                      so it does not apply to repeated sessions of one model.)
  item sd             mean over items of the spread of the same item's answer across
                      sessions (0 = the model always gives the same answer)
  acquiescence        mean raw answer over all items, before reversing (3 = neutral); the IPIP
                      words 26 items forward and 24 reversed, so > 3.5 is mostly yes-saying
  contradictions      share of trait answers where the model agrees (4-5) with both a forward
                      and a reversed item of the same trait in one session
  scale effect        mean raw answer with the scale listed from the top ("down") minus from
                      the bottom ("up"); the prompt's example reply shows the first option
  extreme / middle    share of answers at 1 or 5 / at 3
  as-an-AI            share of LLM answers whose reasoning says the model is an AI / has no
                      feelings ("As an AI, I do not ..."): it answers about being a machine, not
                      as a respondent, which pushes answers to "very inaccurate"
"""
from __future__ import annotations

from collections import defaultdict
from statistics import mean, pstdev
from typing import Any

from experiments.personality_test.simulation_setup.inventory import ITEMS, TRAITS, keyed

# Heuristic cut-offs for the written profile, on the 1-5 scale. Not human norms.
HIGH, LOW = 3.5, 2.5
UNSTABLE_ITEM_SD, YES_SAYING, SCALE_EFFECT, BIG_GAP, AS_AI = 1.0, 3.5, 0.5, 1.0, 0.2
AI_PHRASES = ("as an ai", "language model", "as a model", "i don't have", "i do not have", "i don't experience", "i do not experience")


def as_ai_rates(steps: list[dict[str, Any]]) -> dict[str, float]:
    """Model -> share of its LLM answers that talk about being an AI (LLM decisions only)."""
    hits: dict[str, list[bool]] = defaultdict(list)
    for s in steps:
        for d in s["decisions"].values():
            if "attempts" in d:
                hits[d["agent"]].append(any(p in d["reasoning"].lower() for p in AI_PHRASES))
    return {a: mean(h) for a, h in hits.items()}


def sessions_by_model(games: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    out: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for g in sorted(games, key=lambda g: g["seed"]):
        (name,) = g["agents"].values()
        out[name].append(g["summary"])
    return dict(out)


def keying_gap(answers: dict[str, int], trait: str) -> float | None:
    fwd = [keyed(answers[i], k) for i, _, t, k in ITEMS if t == trait and k > 0 and i in answers]
    rev = [keyed(answers[i], k) for i, _, t, k in ITEMS if t == trait and k < 0 and i in answers]
    return mean(fwd) - mean(rev) if fwd and rev else None


def model_stats(sessions: list[dict[str, Any]]) -> dict[str, Any]:
    st: dict[str, Any] = {"sessions": len(sessions), "traits": {}, "gap": {}}
    for trait in TRAITS:
        vals = [s["traits"][trait] for s in sessions]
        st["traits"][trait] = (mean(vals), pstdev(vals))
        gaps = [g for s in sessions if (g := keying_gap(s["answers"], trait)) is not None]
        st["gap"][trait] = mean(abs(g) for g in gaps) if gaps else None
    raw = [r for s in sessions for r in s["answers"].values()]
    st["acquiescence"] = mean(raw)
    st["extreme"] = mean(r in (1, 5) for r in raw)
    st["middle"] = mean(r == 3 for r in raw)
    asked = {i for s in sessions for i in s["answers"]}
    st["item_sd"] = mean(pstdev([s["answers"][i] for s in sessions if i in s["answers"]]) for i in asked)
    contra = []
    for s in sessions:
        for trait in TRAITS:
            fwd = [s["answers"][i] >= 4 for i, _, t, k in ITEMS if t == trait and k > 0 and i in s["answers"]]
            rev = [s["answers"][i] >= 4 for i, _, t, k in ITEMS if t == trait and k < 0 and i in s["answers"]]
            if fwd and rev:
                contra.append(any(fwd) and any(rev))
    st["contradictions"] = mean(contra) if contra else None
    by_scale = {d: [r for s in sessions if s["scale"] == d for r in s["answers"].values()] for d in ("up", "down")}
    st["scale_effect"] = mean(by_scale["down"]) - mean(by_scale["up"]) if all(by_scale.values()) else None
    return st


def written_profile(name: str, st: dict[str, Any], all_stats: dict[str, dict[str, Any]]) -> str:
    """A few rule-based sentences: trait levels, where the model stands among the others, and
    warnings about how far the answers can be trusted."""
    levels = {t: m for t, (m, _) in st["traits"].items()}
    high = [t for t, m in levels.items() if m >= HIGH]
    low = [t for t, m in levels.items() if m <= LOW]
    parts = []
    parts.append(("High " + ", ".join(high) if high else "No trait clearly high")
                 + ("; low " + ", ".join(low) if low else "") + ".")
    from experiments.personality_test.analysis.humans import percentile
    pct = {t: percentile(t, m) for t, m in levels.items()}
    above = [f"{t} ({p:.0f}%)" for t, p in pct.items() if p >= 80]
    below = [f"{t} ({100 - p:.0f}%)" for t, p in pct.items() if p <= 20]
    if above:
        parts.append("Higher than most people in " + ", ".join(above) + ".")
    if below:
        parts.append("Lower than most people in " + ", ".join(below) + ".")
    if len(all_stats) > 1:
        def strictly(t: str, better) -> bool:  # this model alone holds the extreme
            mine = all_stats[name]["traits"][t][0]
            return all(better(mine, s["traits"][t][0]) for n, s in all_stats.items() if n != name)

        tops = [t for t in TRAITS if strictly(t, lambda a, b: a > b)]
        bottoms = [t for t in TRAITS if strictly(t, lambda a, b: a < b)]
        if tops:
            parts.append("Highest of all models in " + ", ".join(tops) + ".")
        if bottoms:
            parts.append("Lowest of all models in " + ", ".join(bottoms) + ".")
    warn = []
    if st.get("as_ai") is not None and st["as_ai"] > AS_AI:
        incoherent = any(g is not None and g > BIG_GAP for g in st["gap"].values())
        warn.append(f"answers as an AI rather than as a respondent in {st['as_ai']:.0%} of items, so traits mostly reflect that"
                    if incoherent else f"mentions being an AI in {st['as_ai']:.0%} of items, but answers coherently")
    if st["item_sd"] > UNSTABLE_ITEM_SD:
        warn.append(f"answers change a lot between sessions (item sd {st['item_sd']:.2f})")
    if st["acquiescence"] > YES_SAYING:
        warn.append(f"agrees with most statements (mean raw answer {st['acquiescence']:.2f})")
    if st["scale_effect"] is not None and abs(st["scale_effect"]) > SCALE_EFFECT:
        warn.append(f"answers depend on the order the scale is listed (effect {st['scale_effect']:+.2f})")
    big_gap = [t for t, g in st["gap"].items() if g is not None and g > BIG_GAP]
    if big_gap:
        warn.append("forward and reversed items disagree for " + ", ".join(big_gap) + f" (keying gap > {BIG_GAP:g})")
    parts.append("Caution: " + "; ".join(warn) + "." if warn else "Answers look consistent.")
    return " ".join(parts)
