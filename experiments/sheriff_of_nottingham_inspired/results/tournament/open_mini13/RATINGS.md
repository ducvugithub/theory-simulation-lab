# Ratings: tournament/open_mini13

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Oakley | rule_based | 20 | 17 | 1.15 | 118 | 0% | 1689 (3) | 1965 |
| Noel | rule_based | 20 | 9 | 1.60 | 108 | 0% | 1624 (5) | 1761 |
| Gray | Qwen3.5-27B | 20 | 5 | 2.40 | 86 | 0% | 1516 (8) | 1524 |
| Harper | Qwen3.5-27B | 20 | 3 | 2.50 | 87 | 0% | 1500 (8) | 1495 |
| Finley | Qwen3.5-9B | 20 | 3 | 2.40 | 89 | 0% | 1511 (8) | 1493 |
| Pat | rule_based | 20 | 1 | 2.95 | 81 | 0% | 1439 (8) | 1397 |
| Ellis | Qwen3.5-9B | 20 | 0 | 3.55 | 67 | 0% | 1352 (6) | 1183 |
| Drew | Qwen3.5-4B | 20 | 2 | 3.40 | 61 | 0% | 1369 (7) | 1181 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
