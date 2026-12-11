"""Entry point for this experiment (commands: see enabler/cli.py).

  python -m experiments.personality_test.run run --config baselines.yaml     # free, scripted
  python -m experiments.personality_test.run run --config mock_llm.yaml      # free, mock LLM
  python -m experiments.personality_test.run run --config open_ipip.yaml     # open models on vLLM
  python -m experiments.personality_test.run analyze --config open_ipip.yaml
"""
from pathlib import Path

from enabler.cli import experiment_cli
from experiments.personality_test.analysis.report import report
from experiments.personality_test.registry import AGENTS, SITUATIONS

if __name__ == "__main__":
    experiment_cli(Path(__file__).parent, SITUATIONS, AGENTS, report)
