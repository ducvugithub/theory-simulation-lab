# Iterated prisoner's dilemma

Do LLM agents play the repeated prisoner's dilemma the way game theory predicts?

- **Exp 1, hidden rule** (`hidden_rule.yaml`): an LLM agent plays each reference rule
  without being told which one. Does it find the best reply as the game goes on, and can
  it name the rule afterwards?
- **Exp 2, experience** (`experience.yaml`): two veterans play every rule first and write
  a lesson after each game; then they play each other with those lessons. Two rookies
  (same model, no lessons) play each other as the control.

```
registry.py            names the configs can use
run.py                 entry point: run / analyze
simulation_setup/       the game and who can play it
  game.py                PrisonersDilemma: payoffs, rounds, labels come from the config
  actions.py             Move: one tool per move, named by the configured labels
  strategies.py          rule-based players: tit-for-tat, grim trigger, Pavlov, ...
analysis/
  metrics.py             cooperation rate, retaliation rate, ...
  hypotheses.py          what theory predicts, each tied to a metric
  learning.py            best reply to each rule, and how it changes over a game (exp 1)
  report.py              builds summary.md
configs/
  baselines.yaml         reference strategies only (free)
  hidden_rule.yaml       exp 1 on Claude Haiku (paid, ~130 calls)
  experience.yaml        exp 2 on Claude Haiku (paid, ~490 calls)
results/<name>/          steps.jsonl, games.jsonl, config.json, summary.md
```

```bash
python -m experiments.prisoners_dilemma.run run --config baselines.yaml
python -m experiments.prisoners_dilemma.run analyze --config baselines.yaml

python -m experiments.prisoners_dilemma.run run --config hidden_rule.yaml --max-games 1   # one paid game
python -m experiments.prisoners_dilemma.run run --config hidden_rule.yaml                  # the rest; resumes
python -m experiments.prisoners_dilemma.run analyze --config hidden_rule.yaml
```
