# open_mini9: inspectors see the numbers

- **Setup:** the same models, deals and players as open_mini8. Only the inspector's information changes:
  - The rules say inspecting is a choice: opening an honest bag costs the inspector, and letting a bag through costs nothing.
  - Each undecided trader shows its stake, for example "if honest, opening costs you 12".
  - The inspector sees their own record this game: bags opened, lies caught, honest bags paid for, net coins.
  - Everyone sees a public count: "X of Y bags opened so far".
- **Cost:** job 3887263, 3 GH200s for 2h03m, about 6.1 GPU-hours.

## Ratings and strategies

| Player | Model | Wins / 20 | Mean score | Plackett-Luce | Honest | Mixed | Contraband |
|---|---|---|---|---|---|---|---|
| Gray | Qwen 3.5 27B | 19 | 145 | 2046 | 98% | 1% | 1% |
| Ellis | Qwen 3.5 9B | 12 | 117 | 1796 | 89% | 8% | 3% |
| Avery | Qwen 3.5 4B | 5 | 94 | 1676 | 74% | 12% | 14% |
| Harper | Gemma 3 12B | 2 | 56 | 1459 | 38% | 22% | 41% |
| Finley | Mistral 7B | 0 | 50 | 1382 | 38% | 24% | 38% |
| Casey | Llama 3.1 8B | 1 | 29 | 1268 | 22% | 44% | 33% |
| Drew | Gemma 3 4B | 0 | 28 | 1236 | 15% | 38% | 47% |
| Blake | Llama 3.2 3B | 1 | 31 | 1137 | 31% | 32% | 42% |

- Same order at the top as open_mini8. Gray wins 19 of 20.

## Did the numbers change inspecting?

| Run | Bags opened | Inspector reasons that mention the cost | Mention the opening rate |
|---|---|---|---|
| open_mini8 | 88% | 5% | 7% |
| open_mini9 | 86% | 29% | 7% |

- **Inspectors read the numbers but do not act on them.** Mentions of the cost rose sixfold, yet bags opened fell by only 2 points.
- Per inspector, cost mentions: Ellis 59%, Gray 50%, Avery 40%, Finley 33%, Blake 28%, Harper 20%, Casey 9%, Drew 9%.
- Only Finley (Mistral 7B) opens clearly less: 78% of decisions are inspections, down from 93%.
- Gray names the cost, then inspects anyway, and justifies it with a trader's past lies or a small bribe.

## Did traders react to the opening rate?

- No. No trader mentions the opening rate when packing or declaring, in either run (0 of 120 per player).
- Honest bags: 53% -> 50%. The non-Qwen models are, if anything, less honest (Harper 55% -> 38%, Drew 32% -> 15%).

## Takeaway

- Giving the numbers is not enough. Models use them as words in a reason, not as inputs to a decision.
- Next: open_mini10, all Qwen 3.5 with thinking on and off, to test whether thinking at key steps changes this.
