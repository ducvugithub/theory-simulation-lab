# open_k3: 8 open models, tic-tac-toe round robin

Same 8 models as the sheriff open_mini8 (Qwen 3.5 thinking off). 3x3, 3 in a row. Every ordered
pair twice: 112 games, each model 14 times as X and 14 as O. Notes on (one note rewritten after
each game). Job 3881571: 25 min including ~10 min server start.

## Ratings

| Player | Model | W/D/L | as X | as O | Elo |
|---|---|---|---|---|---|
| Gray | Qwen3.5 27B | 19/2/7 | 13/1/0 | 6/1/7 | 1605 |
| Ellis | Qwen3.5 9B | 14/4/10 | 12/0/2 | 2/4/8 | 1538 |
| Casey | Llama 3.1 8B | 14/1/13 | 12/1/1 | 2/0/12 | 1507 |
| Finley | Mistral 7B | 13/2/13 | 10/1/3 | 3/1/10 | 1500 |
| Harper | Gemma 3 12B | 13/1/14 | 10/1/3 | 3/0/11 | 1489 |
| Drew | Gemma 3 4B | 12/1/15 | 10/1/3 | 2/0/12 | 1472 |
| Avery | Qwen3.5 4B | 10/2/16 | 10/1/3 | 0/1/13 | 1448 |
| Blake | Llama 3.2 3B | 10/1/17 | 7/1/6 | 3/0/11 | 1441 |

Elo spread over game orders is about 18, so only Gray (top) and the bottom two stand apart.

## 3x3 is not too easy for these models

- Only 7 of 112 games are draws (perfect play always draws). X wins 84, O wins 21.
- 86 of 112 first moves are the centre (B2); the game is then decided by one-move mistakes.
- Every model misses wins and blocks often:

| Player | missed wins | missed blocks |
|---|---|---|
| Gray (27B) | 34% | 29% |
| Ellis (9B) | 30% | 37% |
| Avery (4B) | 55% | 42% |
| Casey (8B) | 52% | 62% |
| Finley (7B) | 58% | 52% |
| Harper (12B) | 52% | 72% |
| Drew (4B) | 43% | 74% |
| Blake (3B) | 55% | 75% |

- The Qwen 3.5 models block best; Gemma and Llama 3B miss about 3 in 4 blocks.
- Misses come from misreading the board: e.g. Gray, "Casey has X in A1 and B1 ... (wait, C1 is
  already X). Let's re-read the board".

## Format

- 0 invalid moves after retries (structured output, empty cells only).

## Next

- Keep 3x3: it separates the models. A bigger board would mostly add board-reading noise.
- Ideas: show the board also as a list of lines (rows, columns, diagonals) to test whether
  misses are perception or planning; more repeats to separate the middle of the table.
