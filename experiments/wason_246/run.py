"""Entry point for this experiment (commands: see enabler/cli.py).

  python -m experiments.wason_246.run run --config baselines.yaml   # free, scripted players
  python -m experiments.wason_246.run run --config mock_llm.yaml    # free, mock LLM
  python -m experiments.wason_246.run run --config open.yaml        # open models on vLLM
  python -m experiments.wason_246.run analyze --config open.yaml

Add --max-games 1 to try a single game first.
"""
from pathlib import Path

from enabler.cli import experiment_cli
from experiments.wason_246.analysis.report import report
from experiments.wason_246.registry import AGENTS, SITUATIONS

if __name__ == "__main__":
    experiment_cli(Path(__file__).parent, SITUATIONS, AGENTS, report)
