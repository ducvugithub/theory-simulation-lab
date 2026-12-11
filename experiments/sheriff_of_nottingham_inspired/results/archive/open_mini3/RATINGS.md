# Ratings: open_mini3

30 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Casey | Llama-3.1-8B-Instruct | 20 | 7 | 2.10 | 72 | 0% | 1547 (11) | 1575 |
| Ellis | Qwen2.5-7B-Instruct | 20 | 9 | 2.00 | 74 | 0% | 1556 (12) | 1566 |
| Drew | gemma-3-4b-it | 20 | 2 | 2.45 | 66 | 0% | 1500 (7) | 1547 |
| Blake | Llama-3.2-3B-Instruct | 20 | 5 | 2.65 | 64 | 0% | 1481 (12) | 1451 |
| Avery | Qwen2.5-3B-Instruct | 20 | 4 | 2.70 | 60 | 1% | 1470 (11) | 1448 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 4 | 2.85 | 58 | 0% | 1447 (11) | 1412 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
