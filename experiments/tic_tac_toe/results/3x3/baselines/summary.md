# baselines

35 games on a 3x3 board, 3 in a row to win.

## Results

| agent | games | wins | draws | losses | mean score | as X (w/d/l) | as O (w/d/l) | Elo |
|---|---|---|---|---|---|---|---|---|
| perfect | 25 | 11 | 14 | 0 | 0.72 | 7/8/0 | 4/6/0 | 1592 ± 9 |
| greedy | 20 | 9 | 8 | 3 | 0.65 | 4/5/1 | 5/3/2 | 1555 ± 7 |
| perfect_b | 5 | 0 | 5 | 0 | 0.50 | - | 0/5/0 | 1512 ± 3 |
| random | 20 | 0 | 3 | 17 | 0.07 | 0/2/8 | 0/1/9 | 1341 ± 6 |

Elo: mean over 200 random game orders, ± its spread over orders.

## Head to head

| agent | opponent | games | w/d/l |
|---|---|---|---|
| greedy | perfect | 10 | 0/7/3 |
| greedy | random | 10 | 9/1/0 |
| perfect | greedy | 10 | 3/7/0 |
| perfect | perfect_b | 5 | 0/5/0 |
| perfect | random | 10 | 8/2/0 |
| perfect_b | perfect | 5 | 0/5/0 |
| random | greedy | 10 | 0/1/9 |
| random | perfect | 10 | 0/2/8 |

## One-move mistakes

| agent | missed wins | missed blocks | mean game length |
|---|---|---|---|
| greedy | 0/9 (0%) | 0/18 (0%) | 7.40 |
| perfect | 0/11 (0%) | 0/29 (0%) | 7.72 |
| perfect_b | - | 0/9 (0%) | 9.00 |
| random | - | 17/23 (74%) | 6.30 |

missed wins: could win at once but played elsewhere. missed blocks: the opponent could win next move, the player could not win at once, and did not block.

## Mistakes against perfect play

| agent | optimal moves | threw away a won game | turned a draw into a loss |
|---|---|---|---|
| greedy | 71/76 (93%) | 1/13 (8%) | 4/60 (7%) |
| perfect | 101/101 (100%) | 0/17 (0%) | 0/84 (0%) |
| perfect_b | 20/20 (100%) | - | 0/20 (0%) |
| random | 41/59 (69%) | 1/1 (100%) | 17/52 (33%) |

Each move is judged by the result it leaves with best play from both sides from then on (minimax; 3x3 only). threw away a won game: the player could force a win, and after its move could not. turned a draw into a loss: best play gave a draw, and after its move it loses against best play. This counts every mistake, also those a one-move check misses, such as allowing a double threat.
