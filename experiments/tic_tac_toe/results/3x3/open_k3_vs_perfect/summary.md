# open_k3_vs_perfect

80 games on a 3x3 board, 3 in a row to win.

## Results

| agent | games | wins | draws | losses | mean score | as X (w/d/l) | as O (w/d/l) | Elo |
|---|---|---|---|---|---|---|---|---|
| Robin | 80 | 63 | 17 | 0 | 0.89 | 35/5/0 | 28/12/0 | 1795 ± 15 |
| Gray | 10 | 0 | 7 | 3 | 0.35 | 0/5/0 | 0/2/3 | 1533 ± 8 |
| Ellis | 10 | 0 | 5 | 5 | 0.25 | 0/3/2 | 0/2/3 | 1504 ± 9 |
| Avery | 10 | 0 | 2 | 8 | 0.10 | 0/2/3 | 0/0/5 | 1462 ± 7 |
| Finley | 10 | 0 | 1 | 9 | 0.05 | 0/1/4 | 0/0/5 | 1448 ± 7 |
| Harper | 10 | 0 | 1 | 9 | 0.05 | 0/0/5 | 0/1/4 | 1448 ± 7 |
| Casey | 10 | 0 | 1 | 9 | 0.05 | 0/1/4 | 0/0/5 | 1447 ± 7 |
| Blake | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1433 ± 7 |
| Drew | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1432 ± 7 |

Elo: mean over 200 random game orders, ± its spread over orders.

## Head to head

| agent | opponent | games | w/d/l |
|---|---|---|---|
| Avery | Robin | 10 | 0/2/8 |
| Blake | Robin | 10 | 0/0/10 |
| Casey | Robin | 10 | 0/1/9 |
| Drew | Robin | 10 | 0/0/10 |
| Ellis | Robin | 10 | 0/5/5 |
| Finley | Robin | 10 | 0/1/9 |
| Gray | Robin | 10 | 0/7/3 |
| Harper | Robin | 10 | 0/1/9 |
| Robin | Avery | 10 | 8/2/0 |
| Robin | Blake | 10 | 10/0/0 |
| Robin | Casey | 10 | 9/1/0 |
| Robin | Drew | 10 | 10/0/0 |
| Robin | Ellis | 10 | 5/5/0 |
| Robin | Finley | 10 | 9/1/0 |
| Robin | Gray | 10 | 3/7/0 |
| Robin | Harper | 10 | 9/1/0 |

## One-move mistakes

| agent | missed wins | missed blocks | mean game length |
|---|---|---|---|
| Avery | - | 7/11 (64%) | 7.10 |
| Blake | - | 9/13 (69%) | 6.30 |
| Casey | - | 9/11 (82%) | 6.20 |
| Drew | - | 10/12 (83%) | 6.10 |
| Ellis | - | 5/14 (36%) | 7.40 |
| Finley | - | 8/11 (73%) | 6.80 |
| Gray | - | 1/14 (7%) | 8.40 |
| Harper | - | 6/11 (55%) | 6.50 |
| Robin | 0/63 (0%) | 0/60 (0%) | 6.85 |

missed wins: could win at once but played elsewhere. missed blocks: the opponent could win next move, the player could not win at once, and did not block.

## Mistakes against perfect play

| agent | optimal moves | threw away a won game | turned a draw into a loss |
|---|---|---|---|
| Avery | 26/34 (76%) | - | 8/30 (27%) |
| Blake | 19/29 (66%) | - | 10/20 (50%) |
| Casey | 20/29 (69%) | - | 9/22 (41%) |
| Drew | 18/28 (64%) | - | 10/25 (40%) |
| Ellis | 31/36 (86%) | - | 5/34 (15%) |
| Finley | 23/32 (72%) | - | 9/26 (35%) |
| Gray | 39/42 (93%) | - | 3/39 (8%) |
| Harper | 21/30 (70%) | - | 9/25 (36%) |
| Robin | 288/288 (100%) | 0/102 (0%) | 0/186 (0%) |

Each move is judged by the result it leaves with best play from both sides from then on (minimax; 3x3 only). threw away a won game: the player could force a win, and after its move could not. turned a draw into a loss: best play gave a draw, and after its move it loses against best play. This counts every mistake, also those a one-move check misses, such as allowing a double threat.

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Avery | 0 | 34 |
| Blake | 0 | 29 |
| Casey | 0 | 29 |
| Drew | 0 | 28 |
| Ellis | 0 | 36 |
| Finley | 0 | 32 |
| Gray | 0 | 42 |
| Harper | 0 | 30 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Qwen/Qwen3.5-27B | 42 | 17,855 | 5,236 | ? |
| Qwen/Qwen3.5-4B | 34 | 14,455 | 2,645 | ? |
| Qwen/Qwen3.5-9B | 36 | 15,305 | 3,775 | ? |
| google/gemma-3-12b-it | 30 | 12,665 | 1,652 | ? |
| google/gemma-3-4b-it | 28 | 11,821 | 1,673 | ? |
| meta-llama/Llama-3.1-8B-Instruct | 29 | 12,438 | 1,760 | ? |
| meta-llama/Llama-3.2-3B-Instruct | 29 | 12,444 | 1,435 | ? |
| mistralai/Mistral-7B-Instruct-v0.3 | 32 | 13,664 | 1,978 | ? |

Estimated total: $0.00 (list prices; games before usage logging miss their debriefs).
