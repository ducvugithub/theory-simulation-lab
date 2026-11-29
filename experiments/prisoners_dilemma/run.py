"""Run the experiment. Rerunning the same config skips games already finished.

  python -m experiments.prisoners_dilemma.run                       # config.yaml (calls LLMs)
  python -m experiments.prisoners_dilemma.run --config config.baselines.yaml   # free
"""
from __future__ import annotations

import argparse
import logging
from pathlib import Path

from enabler import run_experiment
from experiments.prisoners_dilemma.registry import AGENTS, SITUATIONS

HERE = Path(__file__).parent


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.yaml", help="path, relative to this folder")
    parser.add_argument("--max-games", type=int, default=None, help="run at most N new games")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    result = run_experiment(HERE / args.config, SITUATIONS, AGENTS, max_games=args.max_games)
    print(result)


if __name__ == "__main__":
    main()
