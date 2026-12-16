# Tic-tac-toe: findings

8 open models on vLLM (Roihu), temperature 0.7, structured output. Robin is a minimax
player: a full search on 3x3 (perfect, never loses), and a search 4 moves ahead on 5x5.
Details per run: `3x3/<run>/summary.md` and `5x5/<run>/summary.md`.

| Name | Model |
|---|---|
| Gray | Qwen3.5-27B |
| Ellis | Qwen3.5-9B |
| Avery | Qwen3.5-4B |
| Casey | Llama-3.1-8B |
| Blake | Llama-3.2-3B |
| Harper | Gemma-3-12B |
| Drew | Gemma-3-4B |
| Finley | Mistral-7B-v0.3 |

Views: what the model sees each turn.
- grid: the board only. The real test.
- lines: also every row, column and diagonal with its contents. No reasoning given.
- threats: also the cells where each player would win at once. This does part of the
  reasoning, so it is a diagnostic: it splits "cannot spot the threat" from "does not act on it".

## Summary

- The models play badly: on 3x3 they miss about half of all wins and blocks in one move.
- Bigger Qwen plays better (27B > 9B > 4B), on both boards. Gray (Qwen3.5-27B) is best everywhere.
- The lines view barely helps. The threats view helps a lot: most mistakes are not seeing the threat.
- Qwen and Gemma act on a threat once it is shown. Both Llama models, and Mistral, often do not.
- 5x5 (4 in a row) is much harder: every model lost all 10 games against Robin.

## 3x3, 3 in a row

Grid view, round robin: only 7 of 112 games are draws (perfect play always draws). X wins 84,
O wins 21. 86 of 112 first moves are the centre; the game is then decided by one-move mistakes.
0 invalid moves in every run (structured output offers empty cells only).

Against Robin (perfect play), 10 games each (5 as X, 5 as O). Best possible: 10 draws.

| Name | Model | Draws | Losses | Best moves |
|---|---|---|---|---|
| Gray | Qwen3.5-27B | 7 | 3 | 93% |
| Ellis | Qwen3.5-9B | 5 | 5 | 86% |
| Avery | Qwen3.5-4B | 2 | 8 | 76% |
| Finley | Mistral-7B-v0.3 | 1 | 9 | 72% |
| Harper | Gemma-3-12B | 1 | 9 | 70% |
| Casey | Llama-3.1-8B | 1 | 9 | 69% |
| Blake | Llama-3.2-3B | 0 | 10 | 66% |
| Drew | Gemma-3-4B | 0 | 10 | 64% |

Best moves: share of moves that keep the best result with perfect play from then on.

Round robin (112 games per view): share of best moves.

| Name | Model | Grid | Lines | Threats |
|---|---|---|---|---|
| Gray | Qwen3.5-27B | 85% | 88% | 97% |
| Ellis | Qwen3.5-9B | 75% | 77% | 94% |
| Harper | Gemma-3-12B | 69% | 67% | 89% |
| Avery | Qwen3.5-4B | 70% | 77% | 88% |
| Casey | Llama-3.1-8B | 76% | 73% | 85% |
| Drew | Gemma-3-4B | 71% | 68% | 77% |
| Finley | Mistral-7B-v0.3 | 72% | 65% | 74% |
| Blake | Llama-3.2-3B | 70% | 65% | 72% |

For scale (baselines): random 69%, greedy (win, else block, else centre) 93%.
So in grid view only Gray is clearly better than random, and none matches greedy.

Missed blocks: the opponent could win next move and the model did not block.

| Name | Model | Grid | Lines | Threats |
|---|---|---|---|---|
| Gray | Qwen3.5-27B | 29% | 10% | 0% |
| Ellis | Qwen3.5-9B | 37% | 38% | 0% |
| Harper | Gemma-3-12B | 72% | 62% | 6% |
| Avery | Qwen3.5-4B | 42% | 32% | 17% |
| Casey | Llama-3.1-8B | 62% | 69% | 27% |
| Drew | Gemma-3-4B | 74% | 58% | 32% |
| Finley | Mistral-7B-v0.3 | 52% | 62% | 50% |
| Blake | Llama-3.2-3B | 75% | 63% | 54% |

All models: missed wins 48% / 45% / 25%, missed blocks 55% / 48% / 22%,
drawn games 7 / 16 / 46 (grid / lines / threats).

## 5x5, 4 in a row

Draw with perfect play, like 3x3. Too big for the exact judge, so no "best moves" here.
Robin looks 4 moves ahead; against scripted players (`baselines_k5`) it never lost and drew itself.

Against Robin: every model lost all 10 games. Robin 80 wins, 0 draws.

Round robin (112 games per view): Elo.

| Name | Model | Grid | Lines | Threats |
|---|---|---|---|---|
| Gray | Qwen3.5-27B | 1653 | 1699 | 1644 |
| Ellis | Qwen3.5-9B | 1617 | 1651 | 1607 |
| Avery | Qwen3.5-4B | 1483 | 1527 | 1597 |
| Casey | Llama-3.1-8B | 1560 | 1462 | 1356 |
| Drew | Gemma-3-4B | 1508 | 1429 | 1509 |
| Harper | Gemma-3-12B | 1402 | 1402 | 1500 |
| Blake | Llama-3.2-3B | 1420 | 1403 | 1377 |
| Finley | Mistral-7B-v0.3 | 1357 | 1427 | 1410 |

Missed blocks:

| Name | Model | Grid | Lines | Threats |
|---|---|---|---|---|
| Gray | Qwen3.5-27B | 40% | 42% | 0% |
| Harper | Gemma-3-12B | 85% | 81% | 2% |
| Ellis | Qwen3.5-9B | 71% | 64% | 8% |
| Avery | Qwen3.5-4B | 57% | 58% | 9% |
| Drew | Gemma-3-4B | 92% | 95% | 22% |
| Finley | Mistral-7B-v0.3 | 91% | 88% | 47% |
| Casey | Llama-3.1-8B | 78% | 82% | 58% |
| Blake | Llama-3.2-3B | 74% | 83% | 87% |

All models: missed wins 70% / 64% / 41%, missed blocks 75% / 76% / 32%,
drawn games 6 / 2 / 22 (grid / lines / threats).

- Lines do not help on 5x5: with 28 lines the model still has to find the threat itself.
- Llama ignores the hint: Blake misses 87% of blocks with threats shown; Casey drops from 3rd to last.
- Harper (Gemma-3-12B) with threats blocks almost always but misses 70% of its own wins.

## Open

- A checklist prompt (look for your wins, then the opponent's, then plan) with the grid only:
  does telling a model what to look for help, without giving it the answer?
- Judge 5x5 moves with a depth-limited search (e.g. "allowed a forced loss").
