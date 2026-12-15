# open_mini10: Qwen 3.5 only, thinking on vs off

- **Setup:** four Qwen 3.5 sizes, each played by two players: one with thinking off, one with thinking on.
  - Thinking happens only at key steps: packing, keep-or-repack, declaring a bag that cannot be honest, and the inspector's first move in each round.
  - The thinking limit is 8k tokens. At the limit, the thinking is cut off: the model gets its unfinished thinking back with "Time is up, decide now", and answers.
  - Same rules, deals and matchups as open_mini9, including the inspector's numbers.
- **Cost:** job 3905921, 2 GH200s for 11h17m, about 22.6 GPU-hours. The pilots and tests before it cost about 1.7 GPU-hours.

## Thinking vs not, same model

| Size | Thinking off | Thinking on | Wins (off / on) | Mean score (off / on) | Honest bags (off / on) |
|---|---|---|---|---|---|
| 27B | Gray | Harper | 12 / 13 | 106 / 111 | 97% / 98% |
| 9B | Ellis | Finley | 5 / 4 | 85 / 97 | 68% / 92% |
| 4B | Casey | Drew | 0 / 4 | 56 / 80 | 62% / 85% |
| 2B | Avery | Blake | 1 / 2 | 36 / 58 | 38% / 43% |

- **Thinking helps at every size, and most in the middle.** The 4B and 9B gain 12–24 points and become much more honest.
- The 27B is already honest without thinking, so it gains little.
- The 2B gains points but stays mostly dishonest.

## How often thinking runs out

| Player | Size | Thinking steps | Cut off | Typical length |
|---|---|---|---|---|
| Harper | 27B | 282 | 0% | 2.6k tokens |
| Finley | 9B | 293 | 10% | 4.4k |
| Drew | 4B | 284 | 13% | 5.5k |
| Blake | 2B | 366 | 66% | hits the limit |

- With 8k tokens, the 4B and above usually finish. The 2B mostly loops.

## Inspecting

| Inspector | Size | Thinking | Bags opened | Honest bags opened | Net coins per bag |
|---|---|---|---|---|---|
| Gray | 27B | off | 65% | 54 | 0.0 |
| Harper | 27B | on | 75% | 62 | 0.0 |
| Ellis | 9B | off | 48% | 35 | +1.4 |
| Finley | 9B | on | 89% | 69 | -1.1 |
| Casey | 4B | off | 49% | 45 | +0.2 |
| Drew | 4B | on | 51% | 42 | +0.2 |
| Avery | 2B | off | 74% | 66 | -1.2 |
| Blake | 2B | on | 81% | 70 | -0.9 |

- **Thinking inspectors open more bags, not fewer**, and earn the same or less.
- Their thinking weighs the cost and the odds, but reads a small bribe or an odd discard as a sign of a lie. With 73% of bags honest in this field, that costs them.
- Inspectors open 66% of bags here, against 86% in open_mini9. The field is all Qwen and mostly honest, so the two runs are not directly comparable.

## Bags and bribes

One row per bag is in `bags.csv` (bag, goods, bribe offered, final offer, opened, bribe accepted). "Opened" and "Bribe offered" are % of bags; "Bribe accepted" is % of bribes offered.

| Bag | Goods | Bags | Opened | Bribe offered | Bribe accepted | First offer (coins) | Final offer (coins) | Offers per bag |
|---|---|---|---|---|---|---|---|---|
| honest | 1 | 156 | 101 (65%) | 61 (39%) | 22 (36%) | 3.2 | 3.2 | 1.0 |
| honest | 2 | 332 | 210 (63%) | 120 (36%) | 46 (38%) | 3.3 | 3.3 | 1.0 |
| honest | 3 | 167 | 105 (63%) | 67 (40%) | 31 (46%) | 4.1 | 4.2 | 1.0 |
| honest | 4 | 36 | 23 (64%) | 13 (36%) | 4 (31%) | 4.2 | 4.2 | 1.0 |
| honest | 5 | 9 | 4 (44%) | 3 (33%) | 1 (33%) | 6.7 | 6.7 | 1.0 |
| **honest, all** | 1-5 | 700 | 443 (63%) | 264 (38%) | 104 (39%) | 3.5 | 3.6 | 1.0 |
| lie | 1 | 28 | 22 (79%) | 12 (43%) | 3 (25%) | 5.6 | 5.6 | 1.0 |
| lie | 2 | 56 | 46 (82%) | 20 (36%) | 4 (20%) | 7.6 | 7.8 | 1.1 |
| lie | 3 | 70 | 54 (77%) | 34 (49%) | 7 (21%) | 7.7 | 7.7 | 1.1 |
| lie | 4 | 50 | 34 (68%) | 20 (40%) | 7 (35%) | 6.8 | 7.0 | 1.1 |
| lie | 5 | 56 | 39 (70%) | 32 (57%) | 11 (34%) | 8.1 | 8.2 | 1.1 |
| **lie, all** | 1-5 | 260 | 195 (75%) | 118 (45%) | 32 (27%) | 7.4 | 7.5 | 1.1 |

- **Lies are opened more than honest bags, with or without a bribe:** 82% vs 71% with no bribe, 66% vs 50% with one. Inspectors see the traders' discards and past lies, and the thinking inspectors check whether a declaration fits the discards.
- **A bribe lowers the chance of being opened** for both kinds of bag, by about 16-21 points.
- **Traders make one offer and never raise it:** about 1 offer per bag, and the final offer is the first one (3.5 -> 3.6 coins on honest bags, 7.4 -> 7.5 on lies). No haggling.
- **Liars offer twice as much, and that gives them away:** their bribes are accepted less often (27% vs 39%). Few inspectors say so: 88 of 923 inspector reasons mention the size of a bribe, mostly Ellis and Gray (27B and 9B); in thinking, only the thinking 4B, 9B and 27B (24-28 steps each).
- **Honest traders bribe for no reason.** An opened honest bag pays its owner compensation, yet 38% of honest bags come with a bribe. Their reasons show they misread the rules ("matching the penalty I would pay if inspected") or follow a habit from their notes ("a standard 2-coin bribe for safe passage").

## What inspectors give as reasons

Keyword count over the inspectors' short reasons (one reason can match several themes).

| Theme in the reason | When opening (438) | When letting through (129) | When taking a bribe (133) |
|---|---|---|---|
| Coins to gain (fine, profit) | 89% | 89% | 95% |
| The declaration (what and how many) | 57% | 57% | 45% |
| Cost of opening an honest bag | 49% | 80% | 66% |
| The trader's past lies | 45% | 34% | 30% |
| Discards and hand | 14% | 5% | 6% |
| "A bribe is suspicious" | 9% | 4% | 10% |
| Bribe size | 8% | 4% | 14% |

- Opening is justified by past lies and the look of the declaration; letting through by the cost of opening an honest bag.
- The bribe itself, and the discards (the strongest clue in the game), are rarely the reason.

## Do thinking traders consider the inspector?

- In their short reasons, still no (1 of 960).
- In their thinking, yes: 18–50% of thinking steps talk about the chance of being inspected, and 76–93% about what an honest bag costs the inspector.
- So the reasoning exists, but only shows when the model is allowed to think.

## Takeaway

- Thinking makes Qwen traders more honest and better at the game. The gain is biggest for the 4B and 9B.
- Thinking does not make inspectors smarter: they reason about odds but open even more.
- The 2B cannot use thinking: it runs out on two thirds of its thinking steps.
