# open_mini7: clearer rules plus a keep-or-repack check

- **Setup:** the same 8 players, 40 games and deals as open_mini4 and open_mini6. It keeps the open_mini6 rules text and adds one step:
  - After packing, the game tells each trader: "Your bag holds ... It is TRUE only if you name X" or "Whatever good you name, it is a LIE."
  - The trader then keeps the bag or repacks it once.
- **Cost:** job 3824242, 3 GH200s for 2h07m, about 6.4 GPU-hours, charged to project_2002016.

## Ratings and strategies

| Player | Model | Wins / 20 | Mean score | Plackett-Luce | Honest | Mixed | Contraband |
|---|---|---|---|---|---|---|---|
| Gray | Qwen 2.5 14B | 13 | 88 | 1727 | 83% | 8% | 9% |
| Ellis | Qwen 2.5 7B | 7 | 84 | 1620 | 55% | 20% | 25% |
| Drew | Gemma 3 4B | 7 | 74 | 1612 | 63% | 22% | 14% |
| Harper | Gemma 3 12B | 8 | 72 | 1512 | 27% | 22% | 51% |
| Casey | Llama 3.1 8B | 3 | 64 | 1465 | 29% | 40% | 31% |
| Finley | Mistral 7B | 1 | 52 | 1452 | 28% | 23% | 48% |
| Blake | Llama 3.2 3B | 1 | 37 | 1308 | 19% | 44% | 37% |
| Avery | Qwen 2.5 3B | 1 | 39 | 1304 | 12% | 31% | 58% |

- Gray is first in every run so far. Qwen 7B and the Gemmas follow; the 3B models are last.
- The ranking follows honesty: the three most honest players are the top three.
- Harper is the exception: mostly smuggling, yet the most wins after Gray.

## Did the check help?

| Run | Honest bags | Mixed legal bags | Contraband bags | Bags opened |
|---|---|---|---|---|
| open_mini4 | 23% | 39% | 37% | 86% |
| open_mini6 (clearer rules) | 30% | 32% | 37% | 87% |
| open_mini7 (+ check) | 40% | 26% | 34% | 87% |

- Yes, the best result so far: honest bags 23% -> 40%, mixed 39% -> 26%.
- Repacks: 383 of 960 bags (40%).
  - LIE bag -> TRUE bag: 100 (58 mixed, 42 contraband).
  - LIE bag repacked into another LIE: 238. Many of these "fix" the bag but still leave two goods in it.
  - Kept after hearing "LIE": 107 mixed and 140 contraband.
- Mixed bags are now partly deliberate:
  - Drew keeps a mixed bag as "a simple, verifiable lie".
  - Harper repacks to "lean into the lie" and declare 3 bread over apples and bread.
  - Still confused: Finley repacks "to remove the chicken" yet leaves cheese, bread and apples together.
- Inspectors did not change: they still open about 87% of bags, honest or not. So honesty pays and lying does not.

## Learning (first 10 games -> last 10)

- Ellis: honest 37% -> 73%, mixed 33% -> 7%, score 77 -> 92. The clearest learner so far.
- Gray: honest 75% -> 92%.
- Harper goes the other way: honest 35% -> 18%, score 79 -> 65 (in open_mini6 it improved).
- With 20 games per player, single trends may be noise.
