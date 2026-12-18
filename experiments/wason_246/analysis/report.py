"""Build the markdown report: found the rule, how players tested, by rule breadth, first
announcements, debriefs, LLM validity and usage."""
from __future__ import annotations

from typing import Any

from enabler.report import debrief_section, fmt, group, join_sections, table, usage_section, validity_section
from experiments.wason_246.analysis.metrics import game_rows

BREADTHS = ("broad", "overlap", "narrow")


def _share(rows, num: str, den: str | None = None) -> str:
    n = sum(r[num] for r in rows)
    d = sum(r[den] for r in rows) if den else len(rows)
    return f"{n}/{d} ({n / d:.0%})" if d else "-"


def _mean(rows, key: str) -> str:
    return fmt(sum(r[key] for r in rows) / len(rows)) if rows else "-"


def results_section(rows) -> list[str]:
    body = [[ph, a, str(len(rs)), _share(rs, "solved"), _share(rs, "solved_first"), _mean(rs, "announcements"),
             _mean(rs, "tests"), _mean(rs, "tests_to_first"), _mean(rs, "best_right")] for (ph, a), rs in group(rows, "phase", "agent")]
    return ["## Found the rule", ""] + table(
        ["phase", "agent", "games", "found", "right at first announcement", "mean announcements", "mean tests",
         "tests before first announcement", "best check score (of 8)"], body) + [
        "", "best check score: most check sets right at any one announcement; 8 of 8 is needed to find the rule.",
        "", "Humans (Wason 1960, rule 'increasing'): 6 of 29 were right at their first announcement."]


def testing_section(rows) -> list[str]:
    body = [[ph, a, _share(rs, "positive", "tests"), _share(rs, "surprises", "tests"), _share(rs, "obvious", "tests"),
             _share(rs, "repeats", "tests")] for (ph, a), rs in group(rows, "phase", "agent")]
    return ["## How they tested", ""] + table(
        ["phase", "agent", "positive tests", "surprises", "tests fitting +2", "repeats"], body) + [
        "", "positive tests: the player expected the set to fit its own guess (Klayman and Ha's positive test "
        "strategy). surprises: the answer differed from the expectation; only these can change a guess. "
        "tests fitting +2: sets that fit the obvious guess 'each number 2 more'. repeats: sets already known."]


def breadth_section(rows) -> list[str]:
    body = []
    for (ph, a), rs in group(rows, "phase", "agent"):
        cells = []
        for b in BREADTHS:
            sub = [r for r in rs if r["breadth"] == b]
            cells.append(f"{_share(sub, 'solved')} / {_share(sub, 'positive', 'tests')}" if sub else "-")
        body.append([ph, a, *cells])
    return ["## By rule breadth", ""] + table(["phase", "agent", *BREADTHS], body) + [
        "", "Each cell: found the rule / positive tests. broad: the rule contains every +2 set and more, "
        "so positive tests of a +2 guess never fail. narrow: the rule is +2 itself, where positive tests work. "
        "The theory predicts positive testers do well on narrow rules and badly on broad ones."]


def rule_section(rows) -> list[str]:
    body = [[ph, a, rule, str(len(rs)), _share(rs, "solved"), _share(rs, "too_narrow", "checked_sets"),
             _share(rs, "too_broad", "checked_sets")] for (ph, a, rule), rs in group(rows, "phase", "agent", "rule")]
    return ["## By rule", ""] + table(
        ["phase", "agent", "rule", "games", "found", "check sets: said no, fits (too narrow)",
         "check sets: said yes, does not fit (too broad)"], body)


def first_rules_section(rows) -> list[str]:
    body = [[ph, a, r["rule"], str(r["tests_to_first"]), "yes" if r["solved_first"] else "no",
             " ".join(r["first_rule"].split())[:150]] for (ph, a), rs in group(rows, "phase", "agent") for r in rs]
    return ["## First announcements", ""] + table(["phase", "agent", "secret rule", "after tests", "right", "announced"], body)


def report(cfg: dict[str, Any], games: list[dict[str, Any]], steps: list[dict[str, Any]]) -> str:
    name = cfg.get("name", "wason_246")
    if not games:
        return f"# {name}\n\nNo finished games.\n"
    rows = game_rows(games)
    head = [f"# {name}", "", f"{len(games)} games of the 2-4-6 task (Wason 1960)."]
    return join_sections([
        head, results_section(rows), testing_section(rows), breadth_section(rows), rule_section(rows),
        first_rules_section(rows), debrief_section(rows), validity_section(steps), usage_section(games, steps),
    ])
