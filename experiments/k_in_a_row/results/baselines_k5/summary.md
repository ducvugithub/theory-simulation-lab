# baselines_k5

45 games on a 5x5 board, 4 in a row to win.

## Results

| agent | games | wins | draws | losses | mean score | as X (w/d/l) | as O (w/d/l) | Elo |
|---|---|---|---|---|---|---|---|---|
| depth4 | 35 | 23 | 12 | 0 | 0.83 | 13/7/0 | 10/5/0 | 1670 ± 8 |
| depth2 | 20 | 8 | 8 | 4 | 0.60 | 5/5/0 | 3/3/4 | 1550 ± 9 |
| depth4_b | 5 | 0 | 5 | 0 | 0.50 | - | 0/5/0 | 1523 ± 4 |
| random | 10 | 0 | 0 | 10 | 0.00 | 0/0/5 | 0/0/5 | 1405 ± 4 |
| greedy | 20 | 1 | 1 | 18 | 0.07 | 1/1/8 | 0/0/10 | 1353 ± 7 |

Elo: mean over 200 random game orders, ± its spread over orders.

## Head to head

| agent | opponent | games | w/d/l |
|---|---|---|---|
| depth2 | depth4 | 10 | 0/7/3 |
| depth2 | greedy | 10 | 8/1/1 |
| depth4 | depth2 | 10 | 3/7/0 |
| depth4 | depth4_b | 5 | 0/5/0 |
| depth4 | greedy | 10 | 10/0/0 |
| depth4 | random | 10 | 10/0/0 |
| depth4_b | depth4 | 5 | 0/5/0 |
| greedy | depth2 | 10 | 1/1/8 |
| greedy | depth4 | 10 | 0/0/10 |
| random | depth4 | 10 | 0/0/10 |

## One-move mistakes

| agent | missed wins | missed blocks | mean game length |
|---|---|---|---|
| depth2 | 0/8 (0%) | 3/5 (60%) | 15.05 |
| depth4 | 0/23 (0%) | 0/4 (0%) | 14.49 |
| depth4_b | - | 0/1 (0%) | 25.00 |
| greedy | 0/1 (0%) | 0/22 (0%) | 10.10 |
| random | - | 9/10 (90%) | 7.70 |

missed wins: could win at once but played elsewhere. missed blocks: the opponent could win next move, the player could not win at once, and did not block.
