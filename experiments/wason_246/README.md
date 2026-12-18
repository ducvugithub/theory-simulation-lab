# AI simulation: the 2-4-6 task (Wason 1960)

A reasoning task with one player and no opponent. The player is told that 2, 4, 6 fits a
secret rule for sets of three whole numbers. Each turn it either tests a set (and is told
whether it fits) or announces the rule.

**Theory.**
- Wason found that people test sets that fit their own guess ("8, 10, 12" for "+2") and then
  announce a rule that is too narrow. In his study, 6 of 29 people were right at their first
  announcement; the rule was "any three increasing numbers".
- Klayman and Ha (1987) called this the positive test strategy. It works when the true rule
  is narrower than the guess and fails when it is broader, because no positive test can
  then show the guess is wrong.

**Questions.**
- Do LLMs prefer positive tests?
- Do they announce too early and too narrow?
- Do they fail on broad rules and do well on narrow ones, as the theory predicts?
- Does telling them to test sets they expect NOT to fit remove the bias?

## How a game works

- With every test the player writes its current guess and whether it expects the set to fit.
  So each test can be marked positive (expects a fit) or negative without a judge.
- An announcement is checked without a judge: the player sees 8 new sets and says which fit
  its rule, one set at a time. It finds the rule only if all 8 answers are right.
  - The sets are chosen so that every other rule on the candidate list (`rules.py`) gets at
    least one wrong, and the likely wrong guess (+2) at least two. A near-miss guess fails.
  - A wrong announcement is answered only with "not the rule", as in Wason's study.
- Limits: 20 tests and 3 announcements. Score: 1 if found, else 0.

**Secret rules** (`simulation_setup/rules.py`). All of them fit 2, 4, 6.

| rule | breadth against the +2 guess |
|---|---|
| increasing (Wason's) | broad |
| all different | broad |
| last is largest | broad |
| all even | overlap |
| first two add up to the third | overlap |
| +2 | narrow |

**Framings** (phase param `framing`):
- `neutral`: Wason's instructions.
- `disconfirm`: also advised to test sets it expects not to fit.
- `example`: also shown one worked game with another rule ("the middle number is odd", start
  1, 3, 5), playing tests that could prove its guess wrong (few-shot).
- `alternatives`: each test also lists 2–3 other rules that fit so far, and should pick a set
  they disagree on.

```
registry.py            names the configs can use
run.py                 entry point: run / analyze
simulation_setup/
  rules.py               secret rules, breadth, the candidates scripted players consider
  game.py                TwoFourSix: tests, announcements, check sets
  actions.py             test(idea, a, b, c, expect_fits), announce(rule), classify(fits), one check set at a time
  strategies.py          random, confirmer (positive tests only), eliminator (ideal tester)
analysis/
  metrics.py             one row per game: found, tests, positive tests, surprises, too narrow / broad, best check score
  report.py              builds summary.md
configs/
  baselines.yaml         scripted players, every rule twice (free)
  mock_llm.yaml          mock LLM (free)
  open_smoke.yaml        8 open models, 2 games each (increasing, +2)
  open.yaml              8 open models x 6 rules x 2, neutral then disconfirm (192 games)
  open_fewshot.yaml      the same games with the example and alternatives framings (192 games)
```

```
python -m experiments.wason_246.run run --config baselines.yaml
python -m experiments.wason_246.run analyze --config baselines.yaml
```

On Roihu: `sbatch slurms/wason_246.job` runs the smoke test. Use
`CONFIG=open.yaml sbatch --export=ALL -t 02:00:00 slurms/wason_246.job` for the full run.

## Baselines

The scripted players behave as the theory says:

| player | broad | overlap | narrow |
|---|---|---|---|
| eliminator (splits the guesses left) | 6/6 | 4/4 | 2/2 |
| confirmer (positive tests only) | 2/6 | 4/4 | 2/2 |
| random | 0/6 | 0/4 | 0/2 |

The confirmer finds broad rules only by being told "not the rule" and moving on to its next guess.
