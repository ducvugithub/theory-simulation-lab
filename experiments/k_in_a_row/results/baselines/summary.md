# baselines

10 games on a 3x3 board, 3 in a row to win.

## Results

| agent | games | wins | draws | losses | mean score | as X (w/d/l) | as O (w/d/l) | Elo |
|---|---|---|---|---|---|---|---|---|
| greedy | 10 | 9 | 1 | 0 | 0.95 | 4/1/0 | 5/0/0 | 1599 ± 3 |
| random | 10 | 0 | 1 | 9 | 0.05 | 0/0/5 | 0/1/4 | 1401 ± 3 |

Elo: mean over 200 random game orders, ± its spread over orders.

## Head to head

| agent | opponent | games | w/d/l |
|---|---|---|---|
| greedy | random | 10 | 9/1/0 |
| random | greedy | 10 | 0/1/9 |

## One-move mistakes

| agent | missed wins | missed blocks | mean game length |
|---|---|---|---|
| greedy | 0/9 (0%) | 0/3 (0%) | 6.30 |
| random | - | 9/12 (75%) | 6.30 |

missed wins: could win at once but played elsewhere. missed blocks: the opponent could win next move, the player could not win at once, and did not block.
