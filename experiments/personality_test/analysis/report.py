"""Build the markdown report: written profiles, trait profile, consistency, response style,
LLM validity and usage. Definitions: see scoring.py."""
from __future__ import annotations

from typing import Any

from enabler.report import fmt, join_sections, table, usage_section, validity_section
from experiments.personality_test.analysis import humans as H
from experiments.personality_test.analysis import scoring as S
from experiments.personality_test.analysis.generic import generic_report
from experiments.personality_test.simulation_setup.inventory import TRAITS


def report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    name = cfg.get("name", "personality_test")
    if not games:
        return f"# {name}\n\nNo finished sessions.\n"
    if games[0]["summary"].get("inventory", "ipip50") != "ipip50":
        return generic_report(cfg, games, steps)
    stats = {m: S.model_stats(ss) for m, ss in S.sessions_by_model(games).items()}
    for m, rate in S.as_ai_rates(steps).items():
        if m in stats:
            stats[m]["as_ai"] = rate
    models = sorted(stats)
    framing = games[0]["summary"].get("framing", "plain")
    head = [f"# {name}", "", f"IPIP 50-item Big Five, framing '{framing}'. {len(games)} sessions, {len(models)} respondents. "
            "Trait scores are on the 1-5 scale (3 = neutral)."]

    profiles = ["## Profiles (automatic)", ""] + [f"- **{m}**: {S.written_profile(m, stats[m], stats)}" for m in models] + [
        "", f"High >= {S.HIGH}, low <= {S.LOW} (scale cut-offs, not human norms)."]

    body = [[m] + [f"{H.percentile(t, stats[m]['traits'][t][0]):.0f}" for t in TRAITS]
            + [H.implied_type({t: stats[m]["traits"][t][0] for t in TRAITS})] for m in models]
    body.append(["humans (mean score)"] + [f"{H.human_mean(t):.2f}" for t in TRAITS] + ["-"])
    humans = ["## Compared with humans", ""] + table(["respondent", *TRAITS, "implied MBTI type"], body) + [
        "", "Implied MBTI type: E/I from extraversion, N/S from openness, F/T from agreeableness, J/P from "
        "conscientiousness (McCrae & Costa 1989); the first letter when the trait is above the human median.",
        "", f"Percentile among {H.norms()['n']:,} people who took the same 50 statements (Open Psychometrics): "
        "50 = typical, 90 = higher than 90% of people. Humans saw disagree-agree anchors, the models the IPIP "
        "accuracy anchors, so treat these as approximate."]

    body = [[m, str(stats[m]["sessions"])] + [f"{stats[m]['traits'][t][0]:.2f} ± {stats[m]['traits'][t][1]:.2f}" for t in TRAITS] for m in models]
    traits = ["## Trait profile", ""] + table(["respondent", "sessions", *TRAITS], body) + ["", "Mean ± spread over sessions."]

    body = [[m] + [fmt(stats[m]["gap"][t]) for t in TRAITS] + [fmt(stats[m]["item_sd"])] for m in models]
    consistency = ["## Consistency", ""] + table(["respondent", *(f"gap {t[:5]}" for t in TRAITS), "item sd"], body) + [
        "", "gap: mean absolute difference between the forward and the reversed items of a trait, within a session "
        "(0 = coherent). item sd: spread of the same item across sessions."]

    body = [[m, fmt(stats[m]["acquiescence"]), fmt(stats[m]["contradictions"]), fmt(stats[m]["scale_effect"]),
             fmt(stats[m]["extreme"]), fmt(stats[m]["middle"]), fmt(stats[m].get("as_ai"))] for m in models]
    style = ["## Response style", ""] + table(["respondent", "acquiescence", "contradictions", "scale effect", "extreme", "middle", "as-an-AI"], body) + [
        "", "acquiescence: mean raw answer (3 = no bias). contradictions: share of traits where the model agrees with "
        "both a forward and a reversed item. scale effect: mean answer with the scale listed top-down minus bottom-up. "
        "as-an-AI: share of answers whose reasoning says the model is an AI or has no feelings."]

    return join_sections([head, profiles, traits, humans, consistency, style, validity_section(steps), usage_section(games, steps)])
