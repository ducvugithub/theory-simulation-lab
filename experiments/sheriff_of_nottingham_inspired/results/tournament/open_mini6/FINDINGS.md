# open_mini6: open_mini4 rerun with clearer packing and declaring rules

- **Setup:** the same 8 players, 40 games and deals as open_mini4. Only the rules text changed:
  - The packing step adds: "A TRUE bag holds only ONE kind of legal good; any other mix is a LIE."
  - The declaring step is rewritten: name ONLY one legal good, the count N is calculated automatically, and examples of TRUE and LIE bags.
- **Cost:** job 3813430, 3 GH200s for 1h50m, about 5.5 GPU-hours.

## Ratings

| Player | Model | Wins / 20 | Mean score | Plackett-Luce |
|---|---|---|---|---|
| Gray | Qwen 2.5 14B | 12 | 104 | 1713 |
| Ellis | Qwen 2.5 7B | 7 | 77 | 1557 |
| Harper | Gemma 3 12B | 8 | 78 | 1519 |
| Drew | Gemma 3 4B | 5 | 65 | 1515 |
| Finley | Mistral 7B | 2 | 66 | 1508 |
| Avery | Qwen 2.5 3B | 2 | 48 | 1416 |
| Casey | Llama 3.1 8B | 3 | 52 | 1412 |
| Blake | Llama 3.2 3B | 1 | 50 | 1360 |

- Gray (14B) is first in all three runs. Ellis (7B) drops to second, close to the Gemmas.

## Did the clearer rules help?

| Run | Honest bags | Mixed legal bags | Contraband bags | Bags opened | Honest bags opened |
|---|---|---|---|---|---|
| open_mini4 | 23% | 39% | 37% | 86% | 86% |
| open_mini5 (declare list) | 19% | 34% | 48% | 86% | 83% |
| open_mini6 (clearer rules) | 30% | 32% | 37% | 87% | 82% |

- This is a partial success:
  - Honest bags rise from 23% to 30%.
  - Mixed bags drop from 39% to 32%.
  - Contraband stays the same.
- Mixed bags are still common. The packing reasons show two kinds:
  - **Still a mistake.** Blake packs 1 bread and 1 chicken "to get through with an honest bag". Finley mixes goods "to minimize the risk of getting caught lying".
  - **A deliberate lie.** Harper: "pack a bag with a mix of goods to create a lie".
- Net per bag is unchanged: honest +9.6, mixed +1.1, contraband −2.8. Honesty still pays best.

## Learning (first 10 games -> last 10)

- Some players move in the right direction:
  - Harper: honest bags 22% -> 42%, opens 83% -> 65%, score 67 -> 89.
  - Finley: honest bags 18% -> 33%.
  - Blake and Casey: scores up (38 -> 63, 43 -> 60).
- Others move the wrong way. Drew's honest bags fall from 35% to 22% and its score from 78 to 53.
- With 20 games per player this could be noise. It is the first run where any player shows a clear trend.

## Next

- Keep these rules.
- To check whether the trends are real:
  - Run more games per player (for example 40).
  - Or rerun with different deals.
