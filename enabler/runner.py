"""Runs an experiment config: every phase x matchup x seed x repeat, skipping finished games.

Config keys used here:
  situation, agents, storage        what to build (see the builders)
  matchups, seeds, repeats          the games; or `phases` (below) instead of matchups
  seed_per_matchup                  true -> table i is played once with seed i (one deal each)
  phases                            [{name, matchups, seeds?, params?}], run in order; later
                                    phases can use what agents learned in earlier ones;
                                    `params` overrides situation params for that phase
                                    (e.g. sweep a payoff across phases)
  debrief                           question asked to each LLM agent after every game; the
                                    answer is saved, and agents with `lessons: true` read
                                    their earlier answers in later games
  agents.<name>.display_name       what the other players call this agent (default: its seat,
                                    p0, p1, ...). Give stable names when agents should recognise
                                    each other across games; keep them neutral (no strategy hints)
  max_workers, max_steps            parallel games (agents with lessons run one game at a
                                    time, since each game reads the previous one's notes)
"""
from __future__ import annotations

import logging
import uuid
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from enabler.agents import Decision, LLMAgent, build_agent
from enabler.registry import Registry
from enabler.situations import build_situation, validate_call
from enabler.storage import JsonlStorage, build_storage

logger = logging.getLogger("enabler.runner")


@dataclass(frozen=True)
class GameSpec:
    game_id: str
    phase: str
    matchup: tuple[str, ...]
    seed: int
    repeat: int


def load_config(path: str | Path) -> dict[str, Any]:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def phases_of(cfg: dict[str, Any]) -> list[dict[str, Any]]:
    """The config's phases; a config with plain `matchups` is one phase called 'main'."""
    return cfg.get("phases") or [{"name": "main", "matchups": cfg["matchups"]}]


def situation_cfg(cfg: dict[str, Any], phase_name: str) -> dict[str, Any]:
    """The situation config for one phase: the phase's `params` override the base params."""
    phase = next((p for p in phases_of(cfg) if p["name"] == phase_name), {})
    base = cfg["situation"]
    return {**base, "params": {**base.get("params", {}), **phase.get("params", {})}}


def plan_games(cfg: dict[str, Any], phase: dict[str, Any]) -> list[GameSpec]:
    prefix = f"{phase['name']}|" if "phases" in cfg else ""
    games = []
    for i, matchup in enumerate(phase["matchups"]):
        # seed_per_matchup: table i gets its own deal (seed i), so no deal is played twice
        seeds = [i] if cfg.get("seed_per_matchup") else phase.get("seeds", cfg.get("seeds", [0]))
        for seed in seeds:
            for rep in range(cfg.get("repeats", 1)):
                gid = f"{prefix}{'-vs-'.join(matchup)}|seed={seed}|rep={rep}"
                games.append(GameSpec(gid, phase["name"], tuple(matchup), seed, rep))
    return games


def notes_by_agent(storage: JsonlStorage) -> dict[str, list[str]]:
    """Each agent's debrief answers from finished games, oldest first."""
    notes: dict[str, list[str]] = defaultdict(list)
    for g in sorted(storage.load_games(), key=lambda g: g["finished_at"]):
        for aid, text in g.get("debriefs", {}).items():
            notes[g["agents"][aid]].append(text)
    return notes


def seat_ids(cfg: dict[str, Any], matchup: tuple[str, ...]) -> list[str]:
    """The id each player has inside the game: the config's `seat_names` (names go with the
    seat, so a model's name changes from game to game), else its display_name, else p0, p1, ..."""
    if cfg.get("seat_names"):
        ids = list(cfg["seat_names"][: len(matchup)])
    else:
        ids = [cfg["agents"][n].get("display_name", f"p{i}") for i, n in enumerate(matchup)]
    if len(set(ids)) != len(ids):
        raise ValueError(f"players at one table need different display names: {ids}")
    return ids


def play_game(
    spec: GameSpec,
    cfg: dict[str, Any],
    situations: Registry,
    agents_registry: Registry,
    storage: JsonlStorage,
    config_hash: str = "",
) -> dict[str, Any]:
    agent_ids = seat_ids(cfg, spec.matchup)
    names = dict(zip(agent_ids, spec.matchup))
    sit_cfg = situation_cfg(cfg, spec.phase)
    situation = build_situation(situations, sit_cfg, agent_ids)
    situation.reset(spec.seed)
    agents = {aid: build_agent(n, cfg["agents"][n], agents_registry, aid) for aid, n in names.items()}
    notes = notes_by_agent(storage)
    for aid, agent in agents.items():
        agent.setup(situation.rules(aid), seed=f"{spec.seed}-{spec.repeat}-{aid}", notes=notes.get(names[aid], []))

    run_uid = uuid.uuid4().hex
    max_steps = cfg.get("max_steps", 10_000)
    t = 0
    while not situation.done:
        if t >= max_steps:
            raise RuntimeError(f"{spec.game_id}: exceeded max_steps={max_steps}")
        decisions: dict[str, Decision] = {}
        for aid in situation.active_agents():
            obs = situation.observe(aid)
            decision = agents[aid].act(obs)
            error = validate_call(obs.legal_actions, decision.action)
            if error:  # LLM agents always return a legal action, so this is a strategy bug
                raise RuntimeError(f"{spec.game_id}: agent '{names[aid]}' chose an illegal action: {error}")
            decisions[aid] = decision
        result = situation.step({aid: d.action for aid, d in decisions.items()})
        storage.write_step(
            {
                "game_id": spec.game_id,
                "run_uid": run_uid,
                "t": t,
                "decisions": {
                    aid: {
                        "agent": names[aid],
                        "action": d.action.to_dict(),
                        "reasoning": d.reasoning,
                        "valid": d.valid,
                        **d.meta,
                    }
                    for aid, d in decisions.items()
                },
                "rewards": result.rewards,
                "info": result.info,
            }
        )
        t += 1

    debriefs, debrief_usage = {}, {}
    if cfg.get("debrief"):
        for aid, agent in agents.items():
            answer = agent.debrief(situation.outcome(aid), cfg["debrief"])
            if answer is not None:
                debriefs[aid] = answer
            if getattr(agent, "last_usage", None):
                debrief_usage[aid] = agent.last_usage

    record = {
        "game_id": spec.game_id,
        "run_uid": run_uid,
        "config_hash": config_hash,
        "phase": spec.phase,
        "matchup": list(spec.matchup),
        "agents": names,
        "seed": spec.seed,
        "situation_params": sit_cfg["params"],
        "repeat": spec.repeat,
        "steps": t,
        "scores": situation.scores(),
        "summary": situation.summary(),
        "debriefs": debriefs,
        "debrief_usage": debrief_usage,
        "system_prompts": {aid: a.system for aid, a in agents.items() if isinstance(a, LLMAgent)},
        "finished_at": datetime.now(timezone.utc).isoformat(),
    }
    storage.write_game(record)
    write_note_files(storage, record)
    return record


def write_note_files(storage: JsonlStorage, record: dict[str, Any]) -> None:
    """Append this game's debriefs to notes/<player>.md, one readable file per player that
    grows game by game. Only a view: agents read their notes from games.jsonl."""
    if not record["debriefs"]:
        return
    folder = Path(storage.path) / "notes"
    folder.mkdir(parents=True, exist_ok=True)
    for aid, text in record["debriefs"].items():
        with open(folder / f"{aid}.md", "a", encoding="utf-8") as f:
            f.write(f"## {record['finished_at']}  {record['game_id']}  (model: {record['agents'][aid]}, "
                    f"score: {record['scores'].get(aid)})\n\n{text}\n\n")


def _uses_lessons(cfg: dict[str, Any], games: list[GameSpec]) -> bool:
    names = {n for g in games for n in g.matchup}
    return any(cfg["agents"][n].get("lessons") for n in names)


def run_experiment(
    config_path: str | Path,
    situations: Registry,
    agents_registry: Registry,
    max_games: int | None = None,
    base_dir: str | Path | None = None,
) -> dict[str, int]:
    """Run every unfinished game, phase by phase. Relative storage paths resolve
    against `base_dir` (default: the config file's folder)."""
    config_path = Path(config_path)
    cfg = load_config(config_path)
    storage = build_storage(cfg["storage"], base_dir=base_dir or config_path.parent)
    h = storage.write_config(cfg)
    done = storage.completed_games()
    budget = max_games
    ok = failed = 0

    for phase in phases_of(cfg):
        todo = [g for g in plan_games(cfg, phase) if g.game_id not in done]
        if budget is not None:
            todo, budget = todo[:budget], budget - min(budget, len(todo))
        if not todo:
            continue
        workers = 1 if _uses_lessons(cfg, todo) else cfg.get("max_workers", 4)
        logger.info("phase '%s': %d games to run (%d at a time) -> %s", phase["name"], len(todo), workers, storage.path)
        with ThreadPoolExecutor(max_workers=workers) as pool:
            futures = {pool.submit(play_game, g, cfg, situations, agents_registry, storage, h): g for g in todo}
            for fut in as_completed(futures):
                spec = futures[fut]
                try:
                    rec = fut.result()
                    ok += 1
                    logger.info("done %s scores=%s", spec.game_id, rec["scores"])
                except Exception:
                    failed += 1
                    logger.exception("failed %s (rerun to retry)", spec.game_id)
        if failed:
            logger.warning("stopping before later phases: %d games failed (rerun to retry)", failed)
            break
    return {"skipped": len(done), "ran": ok, "failed": failed}
