# Ratings: open_smoke

1 games.

| Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|
| gemma4b | 1 | 1 | 1.00 | 111 | 2% | 1516 (0) | 1825 |
| llama8b | 1 | 0 | 2.00 | 86 | 3% | 1505 (0) | 1673 |
| llama3b | 1 | 0 | 3.00 | 68 | 24% | 1495 (0) | 1459 |
| qwen7b | 1 | 0 | 4.00 | 52 | 16% | 1484 (0) | 1043 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
