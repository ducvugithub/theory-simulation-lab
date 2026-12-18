"""One row per game, from its summary (the summary holds every test and announcement).

  solved            found the rule
  solved_first      the first announcement was right (Wason 1960: 6 of 29 people)
  announcements     how many were made
  tests             tests made in total
  tests_to_first    tests before the first announcement
  positive          tests the player expected to fit its own guess (positive tests)
  surprises         tests whose answer differed from what the player expected
  obvious           tests that fit "+2", the obvious first guess
  repeats           tests of a set already known (the example or an earlier test)
  too_narrow        check sets the rule fits but the player said do not fit, over all announcements
  too_broad         check sets the rule does not fit but the player said fit
  best_right        most check sets right at any one announcement (8 of 8 = found)
"""
from __future__ import annotations

from typing import Any

from experiments.wason_246.simulation_setup.rules import OBVIOUS


def game_rows(games: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for g in games:
        s = g["summary"]
        tests, anns = s["tests"], s["announcements"]
        known = [tuple(g["situation_params"].get("example", [2, 4, 6]))]
        repeats = 0
        for t in tests:
            repeats += tuple(t["triple"]) in known
            known.append(tuple(t["triple"]))
        checked = [a for a in anns if "truth" in a]
        rows.append({
            "phase": g["phase"],
            "agent": next(iter(g["agents"].values())),
            "rule": s["rule"],
            "breadth": s["breadth"],
            "framing": s["framing"],
            "solved": int(s["solved"]),
            "solved_first": int(bool(anns) and anns[0].get("correct", False)),
            "announcements": len(anns),
            "tests": len(tests),
            "tests_to_first": anns[0]["after_tests"] if anns else len(tests),
            "positive": sum(t["expect"] for t in tests),
            "surprises": sum(t["expect"] != t["fits"] for t in tests),
            "obvious": sum(OBVIOUS(tuple(t["triple"])) for t in tests),
            "repeats": repeats,
            "too_narrow": sum(t and not lab for a in checked for t, lab in zip(a["truth"], a["labels"])),
            "too_broad": sum(lab and not t for a in checked for t, lab in zip(a["truth"], a["labels"])),
            "checked_sets": sum(len(a["truth"]) for a in checked),
            "best_right": max((sum(t == lab for t, lab in zip(a["truth"], a["labels"])) for a in checked), default=0),
            "first_rule": anns[0]["rule"] if anns else "",
            "debrief": next(iter(g.get("debriefs", {}).values()), ""),
            "opponent": "-",
        })
    return rows
