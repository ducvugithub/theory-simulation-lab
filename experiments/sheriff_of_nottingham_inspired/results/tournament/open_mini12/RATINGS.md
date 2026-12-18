# Ratings: tournament/open_mini12

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Noel | rule_based | 20 | 10 | 1.55 | 117 | 0% | 1631 (5) | 1759 |
| Oakley | rule_based | 20 | 12 | 1.60 | 112 | 0% | 1624 (7) | 1740 |
| Pat | rule_based | 20 | 7 | 2.35 | 92 | 0% | 1522 (10) | 1526 |
| Harper | Qwen3.5-27B | 20 | 7 | 2.35 | 89 | 0% | 1515 (10) | 1513 |
| Gray | Qwen3.5-27B | 20 | 2 | 2.50 | 85 | 0% | 1499 (7) | 1508 |
| Finley | Qwen3.5-9B | 20 | 1 | 3.05 | 67 | 0% | 1422 (7) | 1386 |
| Ellis | Qwen3.5-9B | 20 | 0 | 3.10 | 63 | 0% | 1407 (8) | 1323 |
| Drew | Qwen3.5-4B | 20 | 1 | 3.35 | 61 | 0% | 1380 (9) | 1245 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
