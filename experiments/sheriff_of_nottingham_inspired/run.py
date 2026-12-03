"""Entry point for this experiment (commands: see enabler/cli.py).

  python -m experiments.sheriff_of_nottingham_inspired.run run --config baselines.yaml     # free
  python -m experiments.sheriff_of_nottingham_inspired.run run --config one_llm.yaml       # paid
  python -m experiments.sheriff_of_nottingham_inspired.run run --config llm_table.yaml     # paid
  python -m experiments.sheriff_of_nottingham_inspired.run analyze --config one_llm.yaml

Add --max-games 1 to try a single paid game first.
"""
from pathlib import Path

from enabler.cli import experiment_cli
from experiments.sheriff_of_nottingham_inspired.analysis.report import report
from experiments.sheriff_of_nottingham_inspired.registry import AGENTS, SITUATIONS

if __name__ == "__main__":
    experiment_cli(Path(__file__).parent, SITUATIONS, AGENTS, report)
