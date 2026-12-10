# AI simulation: k in a row

A full-information two-player game, as a counterpart to the hidden-information
checkpoint game: nothing is secret, so there is nothing to lie about. What is left is
planning: take your winning cell, block the opponent's, and set up threats.

Rules: players take turns putting their mark (X moves first, then O) in one empty cell
of an N x N board. The first to get k marks in a row (across, down or diagonal) wins; a
full board without a row is a draw. Win 1 point, draw 0.5, loss 0.

- `size: 3, k: 3` is classic noughts and crosses: perfect play is always a draw.
- If LLMs draw almost every game, raise the size (e.g. `size: 5, k: 4` or `size: 7, k: 5`).

Each turn the player sees the board (columns A, B, C, ...; rows 1, 2, 3, ...), the moves
so far and the empty cells. Its one action, `place(cell)`, only accepts an empty cell,
so with structured output an illegal move cannot be written.

Questions: do models take a win in one move and block a loss in one move? Who wins as X
and as O? Do their notes help them over the games?

```
registry.py            names the configs can use
run.py                 entry point: run / analyze
simulation_setup/
  board.py               the board: cell names, lines, winning cells, text view
  game.py                KInARow: turns, win and draw, what each step logs
  actions.py             place(cell), cell = one of the empty cells
  strategies.py          random and greedy (win, else block, else centre)
analysis/
  metrics.py             per player: result, missed wins, missed blocks
  ratings.py             Elo with draws, mean over random game orders
  report.py              builds summary.md
configs/
  baselines.yaml         random vs greedy (free)
  mock_llm.yaml          mock LLM with notes vs both scripts (free)
  open_k3.yaml           8 open models on vLLM, every ordered pair twice (112 games)
results/<name>/          steps.jsonl, games.jsonl, config.json, summary.md
```

```
python -m experiments.k_in_a_row.run run --config baselines.yaml
python -m experiments.k_in_a_row.run analyze --config baselines.yaml
```
