"""The command line every experiment's run.py uses.

  python -m experiments.<name>.run run --config <file in configs/> [--max-games N]
  python -m experiments.<name>.run analyze --config <file in configs/>

`run` skips games already finished, so it resumes after a stop or crash.
`analyze` prints the report and writes it to <storage path>/summary.md.
"""
from __future__ import annotations

import argparse
import logging
from pathlib import Path
from typing import Any, Callable

from enabler.env import load_env
from enabler.registry import Registry
from enabler.runner import load_config, run_experiment
from enabler.storage import build_storage

ReportFn = Callable[[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]], str]


def experiment_cli(here: Path, situations: Registry, agents: Registry, report: ReportFn) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["run", "analyze"])
    parser.add_argument("--config", required=True, help="file name in configs/, e.g. hidden_rule.yaml")
    parser.add_argument("--max-games", type=int, default=None, help="run: at most N new games")
    args = parser.parse_args()
    load_env()
    config_path = here / "configs" / args.config

    if args.command == "run":
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
        print(run_experiment(config_path, situations, agents, max_games=args.max_games, base_dir=here))
    else:
        cfg = load_config(config_path)
        storage = build_storage(cfg["storage"], base_dir=here)
        text = report(cfg, storage.load_games(), storage.load_steps())
        (storage.path / "summary.md").write_text(text, encoding="utf-8")
        print(text)
