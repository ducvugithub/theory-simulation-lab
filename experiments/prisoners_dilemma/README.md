# Iterated prisoner's dilemma

Do LLM agents play the repeated prisoner's dilemma the way game theory predicts?

- `situation.py`: the game rules. Payoffs, rounds and labels come from the config.
- `actions.py`: the two moves, one tool each, named by the configured labels.
- `strategies.py`: reference strategies (tit-for-tat, grim trigger, Pavlov, ...).
- `registry.py`: names the config can use.
- `hypotheses.py`: theory predictions and the metrics that test them.
- `config.yaml`: Claude vs reference strategies (calls the API).
- `config.baselines.yaml`: reference strategies only (free).

```bash
python -m experiments.prisoners_dilemma.run --config config.baselines.yaml
python -m experiments.prisoners_dilemma.analyze --config config.baselines.yaml

python -m experiments.prisoners_dilemma.run --max-games 1   # one paid game first
python -m experiments.prisoners_dilemma.run                 # the rest; resumes if stopped
python -m experiments.prisoners_dilemma.analyze
```

Results land in `results/<name>/`: `steps.jsonl` (every prompt and reply),
`games.jsonl` (one line per game), `config.json` and `summary.md`.
