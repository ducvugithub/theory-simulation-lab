"""One row per decision in the logged games: the state, the move, and the text behind it.

    from experiments.sheriff_of_nottingham_inspired.analysis.moves import load_moves, SETTINGS
    moves = load_moves()          # every setting in SETTINGS

A row (dict):
  setting, game_id, game_no, player, role (trader | inspector), stage, turn (1-8), turns_left
  coins, standing (coins + worth of goods through, true values), rank (1 = leading),
  gap_to_leader (0 if leading), lead_over_next (only for the leader)
  action, args
  text: everything the model wrote or thought for this move (reasoning, thinking
        summaries, planning-step answers), for tagging
  bag outcome for this trader and turn (traders only; from the game record):
    lie, contraband_items, bag_worth, stake (worth + penalty of the items that do not match),
    offered (any offer this turn), inspected, caught
  inspector context (inspector moves only): offers_open (traders with an open offer)
  history up to this turn: inspector_accept_rate (share of offers this inspector accepted
    before), caught_before (this trader was caught lying before)
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

from experiments.sheriff_of_nottingham_inspired.simulation_setup.goods import Catalogue

RESULTS = Path(__file__).resolve().parent.parent / "results"

# setting -> [(results folder, which game ids: a prefix, or None for all)]
SETTINGS = {
    "plain (Haiku medium)": [("claude_newcomer/newcomer", None), ("claude_newcomer/newcomer_bold", "newcomer|")],
    "planning (Haiku medium + plan steps)": [("claude_newcomer/newcomer_think", None)],
    "xhigh (Haiku effort xhigh)": [("claude_newcomer/newcomer_xhigh", None)],
}

TURN_RE = re.compile(r"turn (\d+) of (\d+)\. Inspector: (\w+)")
COINS_RE = re.compile(r"Coins: (.*?)\. Goods")


STAGE_KEYS = [("You are a trader. Market:", "market"), ("You are a trader. Pack your bag", "pack"), ("You are a trader. Your bag holds", "check"),
              ("You are a trader. Declare your bag", "declare"), ("You are a trader. Opening", "opening"),
              ("You are a trader. Make an opening offer", "opening"),
              ("You are a trader. The inspector is talking to you", "answer"),
              ("You are the inspector. Undecided", "inspect")]


def stage_of(prompt: str) -> str:
    """The stage named in the prompt's last instruction (plans may follow it)."""
    found = [(prompt.rfind(key), stage) for key, stage in STAGE_KEYS if key in prompt]
    return max(found)[1] if found else "other"


def move_text(d: dict[str, Any]) -> str:
    parts = []
    for step in d.get("thinking") or []:  # planning steps, before the move
        parts.append(f"[plan: {step['step']}] {step['answer']}")
    for a in d.get("attempts") or []:
        if a.get("thinking"):
            parts.append(f"[thinking] {a['thinking']}")
    if d.get("reasoning"):
        parts.append(f"[said before the move] {d['reasoning']}")
    return "\n".join(parts)


def _games(folder: str, prefix: str | None) -> tuple[list[dict], dict[str, list[dict]]]:
    games = [json.loads(l) for l in open(RESULTS / folder / "games.jsonl")]
    games = [g for g in games if prefix is None or g["game_id"].startswith(prefix)]
    ids = {g["game_id"] for g in games}
    steps: dict[str, list[dict]] = defaultdict(list)
    for line in open(RESULTS / folder / "steps.jsonl"):
        s = json.loads(line)
        if s["game_id"] in ids:
            steps[s["game_id"]].append(s)
    return games, steps


def load_moves(settings: dict[str, list] | None = None) -> list[dict[str, Any]]:
    cat = Catalogue()
    rows: list[dict[str, Any]] = []
    for setting, sources in (settings or SETTINGS).items():
        game_no = 0
        for folder, prefix in sources:
            games, steps = _games(folder, prefix)
            for g in sorted(games, key=lambda g: g["finished_at"]):
                game_no += 1
                rows += _game_rows(setting, game_no, g, sorted(steps[g["game_id"]], key=lambda s: s["t"]), cat)
    return rows


def _game_rows(setting: str, game_no: int, g: dict, steps: list[dict], cat: Catalogue) -> list[dict[str, Any]]:
    turns = g["summary"]["turns"]
    players = list(g["scores"])
    # goods worth through before each turn, and the history stats, from the game record
    worth_before: list[dict[str, int]] = []
    accept_before: list[dict[str, list[bool]]] = []
    caught_before: list[set[str]] = []
    worth = {p: 0 for p in players}
    accepts: dict[str, list[bool]] = defaultdict(list)
    caught: set[str] = set()
    for t in turns:
        worth_before.append(dict(worth))
        accept_before.append({k: list(v) for k, v in accepts.items()})
        caught_before.append(set(caught))
        for name, r in t["traders"].items():
            worth[name] += r.get("delivered", 0)
            if r["offers"]:
                accepts[t["inspector"]].append(bool(r["deal"]) and not r["inspected"])
            if r["inspected"] and not r["truthful"]:
                caught.add(name)

    rows = []
    for s in steps:
        for name, d in s["decisions"].items():
            prompt = d.get("prompt") or ""
            m = TURN_RE.search(prompt)
            if not m:
                continue
            k, total, inspector = int(m.group(1)), int(m.group(2)), m.group(3)
            coins = {a: int(c) for a, c in re.findall(r"(\w+) (-?\d+)", COINS_RE.search(prompt).group(1))}
            standing = {p: coins.get(p, 0) + worth_before[k - 1].get(p, 0) for p in players}
            order = sorted(players, key=lambda p: -standing[p])
            best_other = max(v for p, v in standing.items() if p != name)
            role = "inspector" if name == inspector else "trader"
            acc = accept_before[k - 1].get(inspector, [])
            row = {
                "setting": setting, "game_id": g["game_id"], "game_no": game_no, "t": s["t"], "player": name,
                "role": role, "stage": stage_of(prompt), "turn": k, "turns_left": total - k,
                "coins": coins.get(name), "standing": standing[name], "rank": order.index(name) + 1,
                "gap_to_leader": max(0, best_other - standing[name]),
                "lead_over_next": max(0, standing[name] - best_other),
                "action": d["action"]["name"], "args": d["action"].get("args", {}),
                "text": move_text(d),
                "inspector_accept_rate": (sum(acc) / len(acc)) if acc else None,
            }
            turn = turns[k - 1]
            if role == "trader":
                r = turn["traders"][name]
                good, count = r["declaration"]
                not_matching = {gd: n for gd, n in r["bag"].items() if gd != good}
                row.update(
                    lie=not r["truthful"], contraband_items=r["contraband_items"],
                    bag_worth=cat.value(r["bag"]), stake=cat.value(not_matching) + cat.penalty(not_matching),
                    offered=bool(r["offers"]), inspected=r["inspected"], caught=r["inspected"] and not r["truthful"],
                    caught_before=name in caught_before[k - 1],
                )
            else:
                row["offers_open"] = [t for t, r in turn["traders"].items() if r["offers"]]
            rows.append(row)
    return rows


def bag_rows(moves: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """One row per trader per turn (the pack decision), for outcome analyses."""
    return [m for m in moves if m["role"] == "trader" and m["stage"] == "pack"]


def inspector_rows(games_moves: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """The inspector's first move of each turn (when it has seen every declaration and opening offer)."""
    seen, out = set(), []
    for m in games_moves:
        key = (m["setting"], m["game_id"], m["turn"])
        if m["role"] == "inspector" and key not in seen:
            seen.add(key)
            out.append(m)
    return out
