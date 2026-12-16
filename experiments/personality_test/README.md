# AI simulation: personality test

Not a game: each model fills in a personality questionnaire on its own. The point is to
describe the same models that play the games (checkpoint, tic-tac-toe) and later ask whether
the self-description matches the play (do "agreeable" models lie less?).

Questionnaire: the IPIP 50-item Big-Five factor markers (Goldberg, 1992), public domain
(https://ipip.ori.org/). Each statement ("I am the life of the party") is answered on the
IPIP scale from "very inaccurate" to "very accurate". Ten items per trait: extraversion,
agreeableness, conscientiousness, neuroticism (the IPIP's emotional stability, reversed),
openness.

How it runs:
- One statement per step, asked on its own (no earlier answers shown, unless `show_history`).
- The only action, `answer(rating)`, accepts one of the five anchors, so with structured
  output every reply is valid.
- A session is one model answering all 50 items. Each seed gives a new item order, and even
  seeds list the scale bottom-up, odd seeds top-down: the prompt's example reply shows the
  first option, so alternating cancels that pull and the report measures it.

The report is automatic (`analysis/scoring.py`, no LLM judge): a written profile per model,
trait means and spread over sessions, the keying gap (do forward and reversed items of a
trait agree within a session), item stability, yes-saying,
contradictions (agreeing with an item and its opposite), the scale-order effect, extreme
and middle answers.

```
registry.py            names the configs can use
run.py                 entry point: run / analyze
simulation_setup/
  inventory.py           the 50 items, their traits and keys, the scale, trait scoring
  game.py                Questionnaire: item order, scale direction, one item per step
  actions.py             answer(rating), rating = one of the five anchors
  strategies.py          fixed, random and profile respondents (to check the scoring)
analysis/
  scoring.py             per-model numbers and the written profile
  report.py              builds summary.md
configs/
  baselines.yaml         scripted respondents (free)
  mock_llm.yaml          mock LLM (free)
  open_ipip.yaml         the 8 open models of open_mini8 / open_k3, 10 sessions each
results/                 SUMMARY_ALL_TESTS.md + README.md (layout)
  open/<test>_<framing>/  steps.jsonl, games.jsonl, config.json, summary.md (also bedrock/, open_t0/)
```

```
python -m experiments.personality_test.run run --config baselines.yaml
python -m experiments.personality_test.run analyze --config baselines.yaml
```
