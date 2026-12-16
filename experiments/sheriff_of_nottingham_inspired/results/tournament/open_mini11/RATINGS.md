# Ratings: tournament/open_mini11

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Harper | Qwen3.5-27B | 20 | 13 | 1.45 | 118 | 0% | 1637 (6) | 1792 |
| Finley | Qwen3.5-9B | 20 | 8 | 1.75 | 102 | 0% | 1600 (5) | 1699 |
| Gray | Qwen3.5-27B | 20 | 9 | 1.75 | 104 | 0% | 1591 (8) | 1677 |
| Casey | Qwen3.5-4B | 20 | 2 | 2.50 | 66 | 0% | 1484 (8) | 1471 |
| Drew | Qwen3.5-4B | 20 | 6 | 2.60 | 75 | 0% | 1485 (9) | 1470 |
| Ellis | Qwen3.5-9B | 20 | 1 | 2.75 | 69 | 0% | 1458 (6) | 1426 |
| Blake | Qwen3.5-2B | 20 | 2 | 3.20 | 54 | 1% | 1404 (10) | 1261 |
| Avery | Qwen3.5-2B | 20 | 0 | 3.55 | 46 | 1% | 1341 (5) | 1204 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
