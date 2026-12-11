# Ratings: open_mini2

30 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| qwen7b | Qwen2.5-7B-Instruct | 20 | 15 | 1.30 | 98 | 0% | 1663 (5) | 1810 |
| qwen3b | Qwen2.5-3B-Instruct | 20 | 5 | 2.30 | 74 | 1% | 1526 (10) | 1531 |
| gemma4b | gemma-3-4b-it | 20 | 5 | 2.60 | 67 | 1% | 1486 (10) | 1474 |
| mistral7b | Mistral-7B-Instruct-v0.3 | 20 | 1 | 2.85 | 58 | 2% | 1453 (9) | 1409 |
| llama3b | Llama-3.2-3B-Instruct | 20 | 2 | 3.00 | 50 | 6% | 1433 (9) | 1393 |
| llama8b | Llama-3.1-8B-Instruct | 20 | 2 | 2.95 | 54 | 0% | 1439 (8) | 1384 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
