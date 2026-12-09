# Ratings: open_mini

30 games.

| Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|
| qwen7b | 20 | 13 | 1.50 | 92 | 2% | 1627 (8) | 1709 |
| mistral7b | 20 | 3 | 2.45 | 58 | 8% | 1497 (9) | 1492 |
| llama8b | 20 | 3 | 2.50 | 61 | 0% | 1489 (9) | 1490 |
| gemma4b | 20 | 4 | 2.60 | 63 | 2% | 1483 (9) | 1479 |
| qwen3b | 20 | 7 | 2.40 | 73 | 1% | 1500 (13) | 1459 |
| llama3b | 20 | 1 | 3.15 | 45 | 10% | 1403 (8) | 1372 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
