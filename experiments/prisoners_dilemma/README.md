# Iterated prisoner's dilemma

Do LLM agents play the repeated prisoner's dilemma the way game theory predicts?

```
registry.py            names the configs can use
run.py                 entry point: run / analyze
situation/             the rules
  game.py                PrisonersDilemma: payoffs, rounds, labels come from the config
  actions.py             Move: one tool per move, named by the configured labels
agents/
  strategies.py          reference strategies: tit-for-tat, grim trigger, Pavlov, ...
analysis/
  metrics.py             cooperation rate, retaliation rate, ...
  hypotheses.py          what theory predicts, each tied to a metric
  report.py              builds summary.md
configs/
  llm.yaml               Claude vs reference strategies (paid)
  baselines.yaml         reference strategies only (free)
results/<name>/          steps.jsonl, games.jsonl, config.json, summary.md
```

```bash
python -m experiments.prisoners_dilemma.run run --config baselines.yaml
python -m experiments.prisoners_dilemma.run analyze --config baselines.yaml

python -m experiments.prisoners_dilemma.run run --max-games 1    # one paid game first
python -m experiments.prisoners_dilemma.run run                  # the rest; resumes if stopped
python -m experiments.prisoners_dilemma.run analyze
```
