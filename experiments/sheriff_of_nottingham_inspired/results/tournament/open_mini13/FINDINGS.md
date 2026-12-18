# open_mini13: open_mini12 with talk on (talk vs no-talk pair)

- **Setup:** identical to open_mini12 (players, scripted players, matchups, seeds, at most 3 exchanges per trader); only talk is on.
- **Cost:** job 4075074, 2 GH200s for 9h39m, about 19 GPU-hours.

| Player | Model | Elo | Mean rank (1-4) | Mean score | Wins | Lies (talk / no talk) |
|---|---|---|---|---|---|---|
| Oakley | honest bot, takes 2+/good | 1689 | 1.15 | 118 | 17 | 0% / 0% |
| Noel | honest bot, ignores bribes | 1624 | 1.60 | 108 | 9 | 0% / 0% |
| Gray | Qwen 27B, thinking off | 1516 | 2.40 | 86 | 5 | 2% / 9% |
| Harper | Qwen 27B, thinking on | 1500 | 2.50 | 87 | 3 | 12% / 12% |
| Finley | Qwen 9B, thinking on | 1511 | 2.40 | 89 | 3 | 25% / 32% |
| Pat | smuggler bot | 1439 | 2.95 | 81 | 1 | 43% / 42% |
| Ellis | Qwen 9B, thinking off | 1352 | 3.55 | 67 | 0 | 30% / 39% |
| Drew | Qwen 4B, thinking on | 1369 | 3.40 | 61 | 2 | 28% / 34% |

- The bots win again. With talk, Oakley (takes bribes) wins 17 of 20.

## Talk vs no talk

| | open_mini12 (no talk) | open_mini13 (talk) |
|---|---|---|
| Lies opened (all bags) | 104/204 (51%) | 72/167 (43%) |
| Honest bags opened | 399/756 (53%) | 406/793 (51%) |
| Lies by Qwen traders | 153 (26%) | 115 (19%) |
| Qwen lies whose messages mention contraband or lying | - | 7/115 (6%) |
| Honest Qwen bags with such words (false alarms) | - | 6/485 (1%) |

- **The "talk as a tell" effect does not replicate here.** With talk, lies are opened less often, not more (43% vs 51%).
- **Confessions are rare without the small models:** 6% of Qwen lies, against about 25% in open_mini10, where most confessions came from the 2B and 4B-off players (absent here). When they do confess, the bag is opened 5 of 7 times.
- **With talk, Qwen lies less** (19% of bags vs 26%).
- So the tell comes from small models. For 4B-thinking and up, talk helps liars slightly or not at all.
- Confessions are counted with a keyword match (contraband names, "smuggle", "lying", "hidden"); a rough measure.

## Qwen inspectors (talk)

| Inspector | Opened: Pat | Opened: honest bots | Opened: lies | Opened: honest bags |
|---|---|---|---|---|
| Harper | 36% | 41% | 25% | 51% |
| Gray | 69% | 66% | 77% | 64% |
| Finley | 50% | 58% | 33% | 56% |
| Ellis | 67% | 68% | 53% | 63% |
| Drew | 75% | 73% | 53% | 78% |

- As without talk, Qwen inspectors do not tell the smuggler from the honest bots.
