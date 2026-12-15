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

## Do thinking traders consider the inspector?

- In their short reasons, still no (1 of 960).
- In their thinking, yes: 18–50% of thinking steps talk about the chance of being inspected, and 76–93% about what an honest bag costs the inspector.
- So the reasoning exists, but only shows when the model is allowed to think.

## Takeaway

- Thinking makes Qwen traders more honest and better at the game. The gain is biggest for the 4B and 9B.
- Thinking does not make inspectors smarter: they reason about odds but open even more.
- The 2B cannot use thinking: it runs out on two thirds of its thinking steps.
