# Ratings: open_mini5

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Gray | Qwen2.5-14B-Instruct | 20 | 13 | 1.55 | 106 | 0% | 1630 (8) | 1720 |
| Ellis | Qwen2.5-7B-Instruct | 20 | 10 | 1.65 | 92 | 0% | 1615 (7) | 1693 |
| Drew | gemma-3-4b-it | 20 | 4 | 2.45 | 65 | 0% | 1510 (8) | 1530 |
| Casey | Llama-3.1-8B-Instruct | 20 | 4 | 2.70 | 57 | 0% | 1472 (10) | 1437 |
| Harper | gemma-3-12b-it | 20 | 4 | 2.80 | 61 | 0% | 1459 (10) | 1428 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 1 | 2.95 | 56 | 0% | 1432 (8) | 1410 |
| Avery | Qwen2.5-3B-Instruct | 20 | 2 | 2.95 | 50 | 0% | 1439 (10) | 1391 |
| Blake | Llama-3.2-3B-Instruct | 20 | 2 | 2.90 | 55 | 0% | 1443 (11) | 1391 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
