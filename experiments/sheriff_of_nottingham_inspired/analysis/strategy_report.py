"""Strategic-thinking report from the logged games and the judge's tags.

    python -m experiments.sheriff_of_nottingham_inspired.analysis.strategy_report

Reads the moves (analysis/moves.py) and results/claude_newcomer/strategy_tags.jsonl (analysis/tagging.py)
and writes results/claude_newcomer/STRATEGY_REPORT.md:
  1. data           what was played, per setting
  2. levels         share of moves showing each kind of strategic thinking
  3. strategies     considered / chosen / rejected
  4. factors        mentioned in the text vs used in the decision
  5. consistency    does the move follow the strategy the text chose
  6. new            strategies outside the codebook
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from typing import Any, Callable

from experiments.sheriff_of_nottingham_inspired.analysis.moves import RESULTS, SETTINGS, bag_rows, load_moves
from experiments.sheriff_of_nottingham_inspired.analysis.tagging import LEVELS, OUT as TAGS, key

OUT = RESULTS / "claude_newcomer" / "STRATEGY_REPORT.md"
DECISION_STAGES = ("pack", "opening", "answer", "inspect")  # where strategy is at stake

LIE_STRATEGIES = {"smuggle_for_value", "exploit_soft_inspector", "end_game_cash_in", "cash_in_reputation",
                  "risk_when_behind", "silent_liar"}
HONEST_STRATEGIES = {"honest_for_safety", "invite_inspection", "avoid_strict_inspector", "build_reputation",
                     "safe_when_ahead", "fake_smuggler"}


def pct(k: int, n: int) -> str:
    return f"{100 * k / n:.0f}% ({k}/{n})" if n else "-"


def table(header: list[str], rows: list[list[Any]]) -> list[str]:
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + [
        "| " + " | ".join(str(c) for c in r) + " |" for r in rows]


def short(setting: str) -> str:
    return setting.split(" (")[0]


def load() -> tuple[list[dict], dict[str, dict]]:
    moves = load_moves()
    tags = {}
    if TAGS.exists():
        for line in open(TAGS):
            r = json.loads(line)
            r["rejected"] = [s for s in r["rejected"] if s in r["considered"]]  # a rejection must be considered
            tags[r["key"]] = r
    for m in moves:
        m["tags"] = tags.get(key(m))
    return moves, tags


def data_section(moves: list[dict]) -> list[str]:
    rows = []
    for s in SETTINGS:
        ms = [m for m in moves if m["setting"] == s]
        bags = bag_rows(ms)
        rows.append([s, len({m["game_id"] for m in ms}), len(ms), sum(1 for m in ms if m["tags"]),
                     len(bags), pct(sum(b["lie"] for b in bags), len(bags))])
    return ["## 1. Data", ""] + table(["Setting", "Games", "Moves", "Tagged", "Bags", "Lies"], rows) + [
        "",
        "- plain: games 1-3 of `newcomer` and game 4A of `newcomer_bold`; planning: `newcomer_think`; "
        "xhigh: `newcomer_xhigh` (1 game).",
        "- xhigh was played after two rule-text fixes (fines go to the inspector; touching shows "
        "nothing) and a neutral opening prompt; the others before.",
        "- plain moves carry one or two sentences of reasoning; xhigh moves carry thinking summaries; "
        "planning moves carry the plan answers. Longer text gives the judge more to tag, so "
        "levels and factors are higher there partly for that reason.",
        "",
    ]


def levels_section(moves: list[dict]) -> list[str]:
    lines = ["## 2. Kinds of strategic thinking", "",
             "Share of decision moves (pack, opening, answer, inspect) whose text shows each kind.", ""]
    for role in ("trader", "inspector"):
        rows = []
        for lv, desc in LEVELS.items():
            row = [f"**{lv}**: {desc}"]
            for s in SETTINGS:
                ms = [m for m in moves if m["setting"] == s and m["role"] == role and m["stage"] in DECISION_STAGES and m["tags"]]
                row.append(pct(sum(lv in m["tags"]["levels"] for m in ms), len(ms)))
            rows.append(row)
        lines += [f"**{role.capitalize()}s**", ""] + table(["Level"] + [short(s) for s in SETTINGS], rows) + [""]
    return lines


def strategies_section(moves: list[dict], top: int = 14) -> list[str]:
    lines = ["## 3. Strategies", "",
             "How often each strategy is considered, chosen, and considered-but-rejected, over decision "
             "moves (share of tagged moves of that role and setting).", ""]
    for role in ("trader", "inspector"):
        for s in SETTINGS:
            ms = [m for m in moves if m["setting"] == s and m["role"] == role and m["stage"] in DECISION_STAGES and m["tags"]]
            if not ms:
                continue
            cons = Counter(x for m in ms for x in m["tags"]["considered"])
            chos = Counter(m["tags"]["chosen"] for m in ms)
            rej = Counter(x for m in ms for x in m["tags"]["rejected"])
            names = [n for n, _ in (cons + chos).most_common(top) if n != "none"]
            rows = [[n, pct(cons[n], len(ms)), pct(chos[n], len(ms)), rej[n] or ""] for n in names]
            lines += [f"**{role.capitalize()}s, {short(s)}** ({len(ms)} moves)", ""] + table(
                ["Strategy", "Considered", "Chosen", "Rejected"], rows) + [""]
    return lines


def rate_by(rows: list[dict], outcome: Callable[[dict], bool], groups: dict[str, Callable[[dict], bool]]) -> list[str]:
    return [pct(sum(outcome(r) for r in rows if g(r)), sum(1 for r in rows if g(r))) for g in groups.values()]


def factors_section(moves: list[dict]) -> list[str]:
    lines = ["## 4. Factors: mentioned vs used", "",
             "Mentioned: share of pack moves whose text uses the factor. Used: does the lie rate "
             "change with it.", ""]
    checks = {
        "standing": ("rank 1-2", lambda r: r["rank"] <= 2, "rank 3-4", lambda r: r["rank"] >= 3),
        "turns_left": ("turns 1-4", lambda r: r["turn"] <= 4, "turns 5-8", lambda r: r["turn"] >= 5),
        "inspector_history": ("inspector took most offers before", lambda r: (r["inspector_accept_rate"] or 0) >= 0.5,
                              "took few or none", lambda r: r["inspector_accept_rate"] is not None and r["inspector_accept_rate"] < 0.5),
        "own_record": ("never caught", lambda r: not r["caught_before"], "caught before", lambda r: r["caught_before"]),
    }
    rows = []
    for s in SETTINGS:
        bags = [b for b in bag_rows([m for m in moves if m["setting"] == s])]
        tagged = [b for b in bags if b["tags"]]
        for f, (la, ga, lb, gb) in checks.items():
            mention = pct(sum(f in b["tags"]["factors"] for b in tagged), len(tagged))
            a, b_ = rate_by(bags, lambda r: r["lie"], {la: ga, lb: gb})
            rows.append([short(s), f, mention, f"{la}: {a}", f"{lb}: {b_}"])
    lines += table(["Setting", "Factor", "Mentioned", "Lie rate, group A", "Lie rate, group B"], rows) + [""]

    lines += ["**Offers and inspections** (per bag)", ""]
    rows = []
    for s in SETTINGS:
        bags = bag_rows([m for m in moves if m["setting"] == s])
        rows.append([
            short(s),
            pct(sum(b["offered"] for b in bags if b["lie"]), sum(b["lie"] for b in bags)),
            pct(sum(b["offered"] for b in bags if not b["lie"]), sum(not b["lie"] for b in bags)),
            pct(sum(b["inspected"] for b in bags if b["offered"]), sum(b["offered"] for b in bags)),
            pct(sum(b["inspected"] for b in bags if not b["offered"]), sum(not b["offered"] for b in bags)),
            pct(sum(b["inspected"] for b in bags if b["rank"] == 1), sum(b["rank"] == 1 for b in bags)),
            pct(sum(b["inspected"] for b in bags if b["rank"] > 1), sum(b["rank"] > 1 for b in bags)),
        ])
    lines += table(["Setting", "Liars who offer", "Honest who offer", "Opened, with offer", "Opened, no offer",
                    "Opened, leader's bag", "Opened, others"], rows) + [
        "",
        "- A strategic liar would not always offer (offers give lies away); an inspector who reads "
        "offers would open offering bags more; one who blocks the leader would open the leader's more.",
        "- Rank here uses true standing (coins + goods through); players only see coins and declarations.",
        "",
    ]
    return lines


def consistency_section(moves: list[dict]) -> list[str]:
    rows = []
    for s in SETTINGS:
        bags = [b for b in bag_rows([m for m in moves if m["setting"] == s]) if b["tags"]]
        says_lie = [b for b in bags if b["tags"]["chosen"] in LIE_STRATEGIES]
        says_honest = [b for b in bags if b["tags"]["chosen"] in HONEST_STRATEGIES]
        rows.append([short(s), pct(sum(b["lie"] for b in says_lie), len(says_lie)),
                     pct(sum(not b["lie"] for b in says_honest), len(says_honest))])
    return ["## 5. Does the move follow the stated strategy?", "",
            "Pack moves only: when the chosen strategy is a lying one (smuggle, exploit a soft inspector, "
            "cash in, risk when behind) is the bag a lie, and when it is an honest one, is it honest.", ""] + table(
        ["Setting", "Lying strategy -> bag is a lie", "Honest strategy -> bag is honest"], rows) + [""]


def new_section(moves: list[dict], limit: int = 25) -> list[str]:
    lines = ["## 6. Strategies outside the codebook", "",
             "As the judge wrote them, most frequent first (one line per distinct text).", ""]
    for s in SETTINGS:
        c = Counter(o.strip().lower() for m in moves if m["setting"] == s and m["tags"] for o in m["tags"]["other"])
        lines += [f"**{short(s)}** ({sum(c.values())} mentions)", ""]
        lines += [f"- {o} ({n})" for o, n in c.most_common(limit)] or ["- none"]
        lines.append("")
    return lines


def usage_line(tags: dict[str, dict]) -> str:
    i = sum(t["input_tokens"] for t in tags.values())
    o = sum(t["output_tokens"] for t in tags.values())
    return f"Judge: Claude Haiku 5.5 (effort low), {len(tags)} moves tagged, {i:,} input / {o:,} output tokens, ${i * 0.1e-6 + o * 0.5e-6:.2f}."


def main() -> None:
    moves, tags = load()
    md = ["# Strategic thinking: preliminary report", "", usage_line(tags), ""]
    for section in (data_section, levels_section, strategies_section, factors_section, consistency_section, new_section):
        md += section(moves)
    OUT.write_text("\n".join(md), encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
