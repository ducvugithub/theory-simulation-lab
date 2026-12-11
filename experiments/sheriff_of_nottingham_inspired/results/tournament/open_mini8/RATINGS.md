# Ratings: tournament/open_mini8

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Gray | Qwen3.5-27B | 20 | 16 | 1.20 | 133 | 0% | 1680 (3) | 1969 |
| Ellis | Qwen3.5-9B | 20 | 15 | 1.35 | 110 | 0% | 1658 (6) | 1894 |
| Avery | Qwen3.5-4B | 20 | 3 | 2.15 | 81 | 0% | 1549 (5) | 1634 |
| Harper | gemma-3-12b-it | 20 | 3 | 2.30 | 76 | 0% | 1529 (7) | 1562 |
| Casey | Llama-3.1-8B-Instruct | 20 | 1 | 3.10 | 42 | 0% | 1415 (6) | 1295 |
| Drew | gemma-3-4b-it | 20 | 1 | 3.05 | 45 | 0% | 1423 (6) | 1291 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 0 | 3.30 | 36 | 0% | 1387 (6) | 1230 |
| Blake | Llama-3.2-3B-Instruct | 20 | 1 | 3.50 | 30 | 0% | 1357 (7) | 1126 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
