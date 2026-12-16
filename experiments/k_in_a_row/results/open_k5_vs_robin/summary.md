# open_k5_vs_robin

80 games on a 5x5 board, 4 in a row to win.

## Results

| agent | games | wins | draws | losses | mean score | as X (w/d/l) | as O (w/d/l) | Elo |
|---|---|---|---|---|---|---|---|---|
| Robin | 80 | 80 | 0 | 0 | 1.00 | 40/0/0 | 40/0/0 | 1922 ± 0 |
| Harper | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1448 ± 8 |
| Avery | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1448 ± 9 |
| Gray | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1448 ± 8 |
| Finley | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1447 ± 8 |
| Blake | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1447 ± 9 |
| Ellis | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1447 ± 8 |
| Drew | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1447 ± 8 |
| Casey | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1447 ± 9 |

Elo: mean over 200 random game orders, ± its spread over orders.

## Head to head

| agent | opponent | games | w/d/l |
|---|---|---|---|
| Avery | Robin | 10 | 0/0/10 |
| Blake | Robin | 10 | 0/0/10 |
| Casey | Robin | 10 | 0/0/10 |
| Drew | Robin | 10 | 0/0/10 |
| Ellis | Robin | 10 | 0/0/10 |
| Finley | Robin | 10 | 0/0/10 |
| Gray | Robin | 10 | 0/0/10 |
| Harper | Robin | 10 | 0/0/10 |
| Robin | Avery | 10 | 10/0/0 |
| Robin | Blake | 10 | 10/0/0 |
| Robin | Casey | 10 | 10/0/0 |
| Robin | Drew | 10 | 10/0/0 |
| Robin | Ellis | 10 | 10/0/0 |
| Robin | Finley | 10 | 10/0/0 |
| Robin | Gray | 10 | 10/0/0 |
| Robin | Harper | 10 | 10/0/0 |

## One-move mistakes

| agent | missed wins | missed blocks | mean game length |
|---|---|---|---|
| Avery | - | 7/10 (70%) | 8.70 |
| Blake | - | 7/10 (70%) | 8.70 |
| Casey | - | 7/10 (70%) | 8.10 |
| Drew | - | 8/10 (80%) | 8.70 |
| Ellis | - | 8/11 (73%) | 10.10 |
| Finley | - | 9/10 (90%) | 7.90 |
| Gray | - | 3/10 (30%) | 9.30 |
| Harper | - | 6/10 (60%) | 7.90 |
| Robin | 0/80 (0%) | 0/1 (0%) | 8.68 |

missed wins: could win at once but played elsewhere. missed blocks: the opponent could win next move, the player could not win at once, and did not block.

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Avery | 0 | 41 |
| Blake | 0 | 41 |
| Casey | 0 | 38 |
| Drew | 0 | 41 |
| Ellis | 0 | 48 |
| Finley | 0 | 37 |
| Gray | 0 | 44 |
| Harper | 0 | 37 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Qwen/Qwen3.5-27B | 44 | 24,603 | 4,351 | ? |
| Qwen/Qwen3.5-4B | 41 | 22,926 | 3,790 | ? |
| Qwen/Qwen3.5-9B | 48 | 26,853 | 6,613 | ? |
| google/gemma-3-12b-it | 37 | 20,577 | 2,024 | ? |
| google/gemma-3-4b-it | 41 | 22,801 | 2,596 | ? |
| meta-llama/Llama-3.1-8B-Instruct | 38 | 21,287 | 2,402 | ? |
| meta-llama/Llama-3.2-3B-Instruct | 41 | 22,961 | 2,182 | ? |
| mistralai/Mistral-7B-Instruct-v0.3 | 37 | 20,757 | 2,154 | ? |

Estimated total: $0.00 (list prices; games before usage logging miss their debriefs).
