# Ratings: tournament/open_mini7

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Gray | Qwen2.5-14B-Instruct | 20 | 13 | 1.55 | 88 | 0% | 1626 (7) | 1727 |
| Ellis | Qwen2.5-7B-Instruct | 20 | 7 | 1.95 | 84 | 0% | 1572 (7) | 1620 |
| Drew | gemma-3-4b-it | 20 | 7 | 2.05 | 74 | 0% | 1565 (9) | 1612 |
| Harper | gemma-3-12b-it | 20 | 8 | 2.30 | 72 | 0% | 1522 (10) | 1512 |
| Casey | Llama-3.1-8B-Instruct | 20 | 3 | 2.60 | 64 | 0% | 1484 (11) | 1465 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 1 | 2.75 | 52 | 0% | 1463 (8) | 1452 |
| Blake | Llama-3.2-3B-Instruct | 20 | 1 | 3.35 | 37 | 0% | 1377 (7) | 1308 |
| Avery | Qwen2.5-3B-Instruct | 20 | 1 | 3.30 | 39 | 0% | 1390 (8) | 1304 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
