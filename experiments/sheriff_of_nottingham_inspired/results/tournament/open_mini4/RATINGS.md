# Ratings: open_mini4

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Ellis | Qwen2.5-7B-Instruct | 20 | 12 | 1.55 | 86 | 0% | 1627 (8) | 1719 |
| Gray | Qwen2.5-14B-Instruct | 20 | 12 | 1.55 | 90 | 0% | 1619 (7) | 1707 |
| Drew | gemma-3-4b-it | 20 | 4 | 2.25 | 68 | 0% | 1522 (7) | 1575 |
| Harper | gemma-3-12b-it | 20 | 4 | 2.25 | 72 | 0% | 1530 (8) | 1561 |
| Casey | Llama-3.1-8B-Instruct | 20 | 2 | 2.80 | 56 | 0% | 1446 (10) | 1419 |
| Blake | Llama-3.2-3B-Instruct | 20 | 3 | 2.80 | 57 | 0% | 1450 (10) | 1388 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 3 | 2.80 | 55 | 0% | 1433 (9) | 1361 |
| Avery | Qwen2.5-3B-Instruct | 20 | 1 | 3.25 | 46 | 0% | 1372 (7) | 1270 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
