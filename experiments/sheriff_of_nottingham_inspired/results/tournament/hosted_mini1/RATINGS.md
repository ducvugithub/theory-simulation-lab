# Ratings: tournament/hosted_mini1

40 games.

| Player | Model | Games | Wins | Mean rank | Mean score | Invalid moves | Elo (sd over orders) | Plackett-Luce |
|---|---|---|---|---|---|---|---|---|
| Noel | rule_based | 20 | 11 | 1.65 | 104 | 0% | 1614 (7) | 1719 |
| Oakley | rule_based | 20 | 9 | 1.85 | 100 | 0% | 1588 (9) | 1659 |
| Lane | eu.anthropic.claude-sonnet-5-5 | 20 | 7 | 2.10 | 98 | 0% | 1555 (8) | 1608 |
| Kit | eu.anthropic.claude-sonnet-5-5 | 20 | 7 | 2.10 | 95 | 0% | 1556 (8) | 1606 |
| Pat | rule_based | 20 | 4 | 2.50 | 88 | 0% | 1497 (9) | 1496 |
| Iris | eu.anthropic.claude-haiku-5-5 | 20 | 1 | 2.95 | 81 | 0% | 1435 (8) | 1402 |
| Jules | eu.anthropic.claude-haiku-5-5 | 20 | 1 | 3.10 | 77 | 0% | 1412 (9) | 1334 |
| Morgan | google.gemma-3-27b-it | 20 | 0 | 3.65 | 55 | 0% | 1342 (5) | 1175 |

- Elo: pairs from each game's ranking, K=32/3, mean over 200 random game orders.
- Plackett-Luce: MM fit on full rankings, 400*log10 scale, mean 1500.
- Invalid moves stayed invalid after retries and were replaced by a random legal move.
