# open_mini5: open_mini4 rerun with declaration outcomes and capped notes

- **Setup:** the same 8 players, 40 games and deals as open_mini4. Two changes:
  - The declare step lists, for each legal good, what happens if the bag is opened, and the value that gets through if it is not.
  - Notes are cut at 250 words.
- **Cost:** job 3803221, 3 GH200s for 2h05m, about 6.2 GPU-hours.

## Ratings

| Player | Model | Wins / 20 | Mean score | Plackett-Luce | open_mini4 |
|---|---|---|---|---|---|
| Gray | Qwen 2.5 14B | 13 | 106 | 1720 | 1707 |
| Ellis | Qwen 2.5 7B | 10 | 92 | 1693 | 1719 |
| Drew | Gemma 3 4B | 4 | 65 | 1530 | 1575 |
| Casey | Llama 3.1 8B | 4 | 57 | 1437 | 1419 |
| Harper | Gemma 3 12B | 4 | 61 | 1428 | 1561 |
| Finley | Mistral 7B | 1 | 56 | 1410 | 1361 |
| Avery | Qwen 2.5 3B | 2 | 50 | 1391 | 1270 |
| Blake | Llama 3.2 3B | 2 | 55 | 1391 | 1388 |

- The two Qwen models are clearly at the top again. The rest of the table changes from run to run.
- Moves still invalid after retries: 0%.

## Did the declaration list help?

| | Honest bags | Mixed legal bags | Contraband bags | Bags opened |
|---|---|---|---|---|
| open_mini4 | 23% | 39% | 37% | 86% |
| open_mini5 | 19% | 34% | 48% | 86% |

- Mixed bags drop by 5 points, but contraband rises by 11 and honest bags drop by 4. Overall there are more lies, not fewer.
- Average net per bag for the trader is unchanged. Honest is +9.4, mixed +0.7, contraband −2.2.
- Models read the list: 31% of declare reasonings quote a fine or a value from it. Some quote it wrongly. For example, Avery packed 5 different goods and wrote that declaring chicken "avoids confiscating any other cards".
- The list comes after packing, so it can only change the declaration, not what is in the bag. To change the bag, the facts would have to be shown at packing time.
- Inspectors open 86% of bags, as before.

## Notes

- The cap works: no note is longer than 250 words.
- Most notes are cut mid-sentence: 128 of 160 hit the limit. Only Gray and Harper often stay under it.
- There is still no sign of learning from the first 10 games to the last 10.

## Next

- Show the outcome facts at packing time, so they can change what goes in the bag.
- Or accept that models up to 14B do not use the facts, and test a stronger model (32B or 70B).
