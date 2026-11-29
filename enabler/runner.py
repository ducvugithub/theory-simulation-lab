"""Runs an experiment config: every matchup x seed x repeat, skipping finished games.

Config keys used here: situation, agents, matchups, seeds, repeats, storage,
max_workers, max_steps.
"""
from __future__ import annotations

import logging
import uuid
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
    matchup: tuple[str, ...]
    seed: int
    repeat: int


def load_config(path: str | Path) -> dict[str, Any]:
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def plan_games(cfg: dict[str, Any]) -> list[GameSpec]:
    games = []
    for matchup in cfg["matchups"]:
        for seed in cfg.get("seeds", [0]):
            for rep in range(cfg.get("repeats", 1)):
                gid = f"{'-vs-'.join(matchup)}|seed={seed}|rep={rep}"
                games.append(GameSpec(gid, tuple(matchup), seed, rep))
    return games


def play_game(
    spec: GameSpec,
    cfg: dict[str, Any],
    situations: Registry,
    agents_registry: Registry,
    storage: JsonlStorage,
    config_hash: str = "",
) -> dict[str, Any]:
    agent_ids = [f"p{i}" for i in range(len(spec.matchup))]
    names = dict(zip(agent_ids, spec.matchup))
    situation = build_situation(situations, cfg["situation"], agent_ids)
    situation.reset(spec.seed)
    agents = {aid: build_agent(n, cfg["agents"][n], agents_registry, aid) for aid, n in names.items()}
    for aid, agent in agents.items():
        agent.setup(situation.rules(aid), seed=f"{spec.seed}-{spec.repeat}-{aid}")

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

    record = {
        "game_id": spec.game_id,
        "run_uid": run_uid,
        "config_hash": config_hash,
        "matchup": list(spec.matchup),
        "agents": names,
        "seed": spec.seed,
        "repeat": spec.repeat,
        "steps": t,
        "scores": situation.scores(),
        "summary": situation.summary(),
        "system_prompts": {aid: a.system for aid, a in agents.items() if isinstance(a, LLMAgent)},
        "finished_at": datetime.now(timezone.utc).isoformat(),
    }
    storage.write_game(record)
    return record


def run_experiment(
    config_path: str | Path,
    situations: Registry,
    agents_registry: Registry,
    max_games: int | None = None,
    base_dir: str | Path | None = None,
) -> dict[str, int]:
    """Run every unfinished game. Relative storage paths resolve against `base_dir`
    (default: the config file's folder)."""
    config_path = Path(config_path)
    cfg = load_config(config_path)
    storage = build_storage(cfg["storage"], base_dir=base_dir or config_path.parent)
    h = storage.write_config(cfg)
    done = storage.completed_games()
    todo = [g for g in plan_games(cfg) if g.game_id not in done]
    if max_games is not None:
        todo = todo[:max_games]
    logger.info("%d games already done, %d to run -> %s", len(done), len(todo), storage.path)

    ok = failed = 0
    with ThreadPoolExecutor(max_workers=cfg.get("max_workers", 4)) as pool:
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
    return {"skipped": len(done), "ran": ok, "failed": failed}
