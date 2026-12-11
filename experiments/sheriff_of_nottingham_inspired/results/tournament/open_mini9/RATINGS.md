# Ratings: tournament/open_mini9

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Gray | Qwen3.5-27B | 20 | 19 | 1.05 | 145 | 0% | 1702 (3) | 2046 |
| Ellis | Qwen3.5-9B | 20 | 12 | 1.55 | 117 | 0% | 1629 (6) | 1796 |
| Avery | Qwen3.5-4B | 20 | 5 | 1.95 | 94 | 0% | 1577 (5) | 1676 |
| Harper | gemma-3-12b-it | 20 | 2 | 2.55 | 56 | 0% | 1494 (7) | 1459 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 0 | 2.80 | 50 | 0% | 1456 (5) | 1382 |
| Casey | Llama-3.1-8B-Instruct | 20 | 1 | 3.25 | 29 | 0% | 1396 (6) | 1268 |
| Drew | gemma-3-4b-it | 20 | 0 | 3.35 | 28 | 0% | 1383 (6) | 1236 |
| Blake | Llama-3.2-3B-Instruct | 20 | 1 | 3.50 | 31 | 0% | 1362 (8) | 1137 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
