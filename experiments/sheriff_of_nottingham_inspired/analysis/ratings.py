"""Ratings of the models in a tournament, from the final ranks of each game.

    python -m experiments.sheriff_of_nottingham_inspired.analysis.ratings tournament/open_mini7 [more folders]

Per model (config agent id): games, wins, mean rank, mean score, the share of its moves that
were invalid even after retries (these become random moves), and two ratings:
  elo  each game is split into pairs (1st beats 2nd, 3rd and 4th; 2nd beats 3rd and 4th; ...),
       K is divided by the number of opponents. Elo depends on game order, so it is the mean
       over 200 random orders (with the spread over orders).
  pl   Plackett-Luce strength (the probability model for full rankings), fitted with the
       MM algorithm (Hunter 2004), shown on an Elo-like scale (400 * log10, mean 1500).
Ties in score share the better rank.
Writes results/<first folder>/RATINGS.md and prints it.
"""
from __future__ import annotations

import json
import math
import random
import sys
from collections import defaultdict
from statistics import mean, pstdev

from experiments.sheriff_of_nottingham_inspired.analysis.moves import RESULTS


def load_games(folders: list[str]) -> list[dict]:
    games = []
    for f in folders:
        games += [json.loads(l) for l in open(RESULTS / f / "games.jsonl") if l.strip()]
    return sorted(games, key=lambda g: g["finished_at"])


def ranking(g: dict) -> list[list[str]]:
    """Model ids from first to last, grouped where scores tie."""
    by_score = defaultdict(list)
    for name, score in g["scores"].items():
        by_score[score].append(g["agents"][name])
    return [by_score[s] for s in sorted(by_score, reverse=True)]


def elo(games: list[dict], k: float = 32.0, start: float = 1500.0) -> dict[str, float]:
    r: dict[str, float] = defaultdict(lambda: start)
    for g in games:
        groups = ranking(g)
        players = [p for grp in groups for p in grp]
        place = {p: i for i, grp in enumerate(groups) for p in grp}
        kk = k / (len(players) - 1)
        delta = defaultdict(float)
        for i, a in enumerate(players):
            for b in players[i + 1:]:
                s = 0.5 if place[a] == place[b] else float(place[a] < place[b])
                e = 1 / (1 + 10 ** ((r[b] - r[a]) / 400))
                delta[a] += kk * (s - e)
                delta[b] -= kk * (s - e)
        for p, d in delta.items():
            r[p] += d
    return dict(r)


def plackett_luce(games: list[dict], iters: int = 500) -> dict[str, float]:
    """MM fit; ties are broken arbitrarily (rare with scores)."""
    orders = [[p for grp in ranking(g) for p in grp] for g in games]
    players = sorted({p for o in orders for p in o})
    w = {p: 1.0 for p in players}
    wins = defaultdict(float)  # times p was chosen at a stage (every place but last)
    for o in orders:
        for p in o[:-1]:
            wins[p] += 1
    for _ in range(iters):
        denom = defaultdict(float)
        for o in orders:
            for j in range(len(o) - 1):
                rest = o[j:]
                tot = sum(w[q] for q in rest)
                for q in rest:
                    denom[q] += 1 / tot
        new = {p: (wins[p] + 0.1) / (denom[p] + 0.1) for p in players}  # small prior keeps 0-win players finite
        norm = math.exp(mean(math.log(v) for v in new.values()))
        w = {p: v / norm for p, v in new.items()}
    return {p: 1500 + 400 * math.log10(v) for p, v in w.items()}


def invalid_rates(folders: list[str]) -> dict[str, float]:
    bad, total = defaultdict(int), defaultdict(int)
    for f in folders:
        agents_of = {}
        for l in open(RESULTS / f / "games.jsonl"):
            g = json.loads(l)
            agents_of[g["run_uid"]] = g["agents"]  # run_uid: steps of failed tries are left out
        for l in open(RESULTS / f / "steps.jsonl"):
            s = json.loads(l)
            names = agents_of.get(s["run_uid"])
            if not names:
                continue
            for name, d in s["decisions"].items():
                total[names[name]] += 1
                bad[names[name]] += not d.get("valid", True)
    return {p: bad[p] / total[p] for p in total}


def main(folders: list[str]) -> None:
    games = load_games(folders)
    stats = defaultdict(lambda: {"games": 0, "wins": 0, "ranks": [], "scores": []})
    for g in games:
        for place, grp in enumerate(ranking(g), 1):
            for p in grp:
                st = stats[p]
                st["games"] += 1
                st["wins"] += place == 1
                st["ranks"].append(place)
        for name, score in g["scores"].items():
            stats[g["agents"][name]]["scores"].append(score)
    rng = random.Random(0)
    runs = []
    for _ in range(200):
        order = games[:]
        rng.shuffle(order)
        runs.append(elo(order))
    elo_mean = {p: mean(r[p] for r in runs) for p in stats}
    elo_sd = {p: pstdev([r[p] for r in runs]) for p in stats}
    pl = plackett_luce(games)
    inv = invalid_rates(folders)
    rows = sorted(stats, key=lambda p: -pl[p])
    model = models_of(folders)
    md = [f"# Ratings: {', '.join(folders)}", "", f"{len(games)} games.", "",
          "| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |",
          "|---|---|---|---|---|---|---|---|---|"]
    for p in rows:
        st = stats[p]
        md.append(f"| {p} | {model.get(p, '')} | {st['games']} | {st['wins']} | {mean(st['ranks']):.2f} | {mean(st['scores']):.0f} | "
                  f"{100 * inv.get(p, 0):.0f}% | {elo_mean[p]:.0f} ({elo_sd[p]:.0f}) | {pl[p]:.0f} |")
    md += ["", "- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.",
           "- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.",
           "- Invalid moves stayed invalid after retries and were replaced by a random legal move.", ""]
    out = RESULTS / folders[0] / "RATINGS.md"
    out.write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


def models_of(folders: list[str]) -> dict[str, str]:
    """Player (config agent id) -> the model behind it, from each run's saved config."""
    out: dict[str, str] = {}
    for folder in folders:
        cfg = json.loads((RESULTS / folder / "config.json").read_text(encoding="utf-8"))
        cfg = cfg.get("config", cfg)
        for name, a in cfg.get("agents", {}).items():
            out[name] = (a.get("llm") or {}).get("model", a.get("type", "")).split("/")[-1]
    return out


if __name__ == "__main__":
    main(sys.argv[1:] or ["tournament/open_mini7"])
