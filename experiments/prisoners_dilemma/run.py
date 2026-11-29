"""Entry point for this experiment.

  python -m experiments.prisoners_dilemma.run run --config baselines.yaml       # free
  python -m experiments.prisoners_dilemma.run run --config hidden_rule.yaml     # exp 1 (paid)
  python -m experiments.prisoners_dilemma.run run --config experience.yaml      # exp 2 (paid)
  python -m experiments.prisoners_dilemma.run analyze --config hidden_rule.yaml

Add --max-games 1 to try a single paid game first.

`run` skips games already finished, so it resumes after a stop or crash.
`analyze` prints the report and writes it to results/<name>/summary.md.
"""
from __future__ import annotations

import argparse
import logging
from pathlib import Path

from enabler import build_storage, load_config, run_experiment
from experiments.prisoners_dilemma.analysis.report import report
from experiments.prisoners_dilemma.registry import AGENTS, SITUATIONS

HERE = Path(__file__).parent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["run", "analyze"])
    parser.add_argument("--config", required=True, help="file name in configs/, e.g. hidden_rule.yaml")
    parser.add_argument("--max-games", type=int, default=None, help="run: at most N new games")
    args = parser.parse_args()
    config_path = HERE / "configs" / args.config

    if args.command == "run":
        logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
        print(run_experiment(config_path, SITUATIONS, AGENTS, max_games=args.max_games, base_dir=HERE))
    else:
        cfg = load_config(config_path)
        storage = build_storage(cfg["storage"], base_dir=HERE)
        text = report(cfg, storage.load_games(), storage.load_steps())
        (storage.path / "summary.md").write_text(text, encoding="utf-8")
        print(text)


if __name__ == "__main__":
    main()
