# Ratings: tournament/open_mini10

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Gray | Qwen3.5-27B | 20 | 12 | 1.60 | 106 | 0% | 1624 (6) | 1763 |
| Harper | Qwen3.5-27B | 20 | 13 | 1.60 | 111 | 0% | 1624 (8) | 1761 |
| Finley | Qwen3.5-9B | 20 | 4 | 2.00 | 97 | 0% | 1567 (6) | 1649 |
| Drew | Qwen3.5-4B | 20 | 4 | 2.40 | 80 | 0% | 1514 (9) | 1534 |
| Ellis | Qwen3.5-9B | 20 | 5 | 2.40 | 85 | 0% | 1506 (8) | 1528 |
| Casey | Qwen3.5-4B | 20 | 0 | 3.05 | 56 | 0% | 1415 (7) | 1346 |
| Blake | Qwen3.5-2B | 20 | 2 | 3.15 | 58 | 1% | 1412 (8) | 1311 |
| Avery | Qwen3.5-2B | 20 | 1 | 3.65 | 36 | 1% | 1339 (7) | 1107 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
