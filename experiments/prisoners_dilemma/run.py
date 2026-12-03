"""Entry point for this experiment (commands: see enabler/cli.py).

  python -m experiments.prisoners_dilemma.run run --config baselines.yaml       # free
  python -m experiments.prisoners_dilemma.run run --config hidden_rule.yaml     # exp 1 (paid)
  python -m experiments.prisoners_dilemma.run run --config experience.yaml      # exp 2 (paid)
  python -m experiments.prisoners_dilemma.run analyze --config hidden_rule.yaml

Add --max-games 1 to try a single paid game first.
"""
from pathlib import Path

from enabler.cli import experiment_cli
from experiments.prisoners_dilemma.analysis.report import report
from experiments.prisoners_dilemma.registry import AGENTS, SITUATIONS

if __name__ == "__main__":
    experiment_cli(Path(__file__).parent, SITUATIONS, AGENTS, report)
