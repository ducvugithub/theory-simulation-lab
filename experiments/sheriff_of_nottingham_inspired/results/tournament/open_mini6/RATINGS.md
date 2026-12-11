# Ratings: open_mini6

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Gray | Qwen2.5-14B-Instruct | 20 | 12 | 1.60 | 104 | 0% | 1623 (8) | 1713 |
| Ellis | Qwen2.5-7B-Instruct | 20 | 7 | 2.20 | 77 | 0% | 1539 (10) | 1557 |
| Harper | gemma-3-12b-it | 20 | 8 | 2.25 | 78 | 0% | 1529 (12) | 1519 |
| Drew | gemma-3-4b-it | 20 | 5 | 2.50 | 65 | 0% | 1503 (9) | 1515 |
| Finley | Mistral-7B-Instruct-v0.3 | 20 | 2 | 2.50 | 66 | 0% | 1498 (8) | 1508 |
| Avery | Qwen2.5-3B-Instruct | 20 | 2 | 2.90 | 48 | 1% | 1442 (9) | 1416 |
| Casey | Llama-3.1-8B-Instruct | 20 | 3 | 2.85 | 52 | 0% | 1450 (11) | 1412 |
| Blake | Llama-3.2-3B-Instruct | 20 | 1 | 3.10 | 50 | 0% | 1416 (9) | 1360 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
