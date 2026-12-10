"""Entry point for this experiment (commands: see enabler/cli.py).

  python -m experiments.k_in_a_row.run run --config baselines.yaml      # free, scripted players
  python -m experiments.k_in_a_row.run run --config mock_llm.yaml       # free, mock LLM
  python -m experiments.k_in_a_row.run run --config open_k3.yaml        # open models on vLLM
  python -m experiments.k_in_a_row.run analyze --config open_k3.yaml

Add --max-games 1 to try a single game first.
"""
from pathlib import Path

from enabler.cli import experiment_cli
from experiments.k_in_a_row.analysis.report import report
from experiments.k_in_a_row.registry import AGENTS, SITUATIONS

if __name__ == "__main__":
    experiment_cli(Path(__file__).parent, SITUATIONS, AGENTS, report)
