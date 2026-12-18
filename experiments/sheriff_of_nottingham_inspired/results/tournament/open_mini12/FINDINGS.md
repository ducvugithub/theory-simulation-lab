# open_mini12: Qwen 3.5 + scripted players, no talk

- **Setup:** open_mini11's no-talk game. Qwen 3.5 27B (Gray off, Harper on), 9B (Ellis off, Finley on), 4B (Drew on), plus the scripted players of hosted_mini1 (Noel, Oakley, Pat, same settings).
- **Cost:** job 4072639, 2 GH200s for 9h27m, about 19 GPU-hours.
- The talk version is open_mini13; the talk vs no-talk comparison is in `open_mini13/FINDINGS.md`.

| Player | Model | Elo | Mean rank (1-4) | Mean score | Wins | Lies |
|---|---|---|---|---|---|---|
| Noel | honest bot, ignores bribes | 1631 | 1.55 | 117 | 10 | 0% |
| Oakley | honest bot, takes 2+/good | 1624 | 1.60 | 112 | 12 | 0% |
| Pat | smuggler bot | 1522 | 2.35 | 92 | 7 | 42% |
| Harper | Qwen 27B, thinking on | 1515 | 2.35 | 89 | 7 | 12% |
| Gray | Qwen 27B, thinking off | 1499 | 2.50 | 85 | 2 | 9% |
| Finley | Qwen 9B, thinking on | 1422 | 3.05 | 67 | 1 | 32% |
| Ellis | Qwen 9B, thinking off | 1407 | 3.10 | 63 | 0 | 39% |
| Drew | Qwen 4B, thinking on | 1380 | 3.35 | 61 | 1 | 34% |

- **The bots beat every Qwen player, by more than they beat Claude:** Noel scores 28 more than the best Qwen (Harper); against Claude the gap to Sonnet was 6.
- **Even the smuggler bot ranks above all Qwen players**, because Qwen inspectors do not catch it.

## Qwen inspectors do not tell liars apart

| Inspector | Opened: Pat | Opened: honest bots | Opened: lies | Opened: honest bags |
|---|---|---|---|---|
| Harper | 71% | 50% | 29% | 46% |
| Gray | 75% | 74% | 69% | 78% |
| Finley | 72% | 78% | 73% | 77% |
| Ellis | 78% | 74% | 82% | 60% |
| Drew | 38% | 63% | 48% | 59% |

- They open the smuggler and the honest bots about equally. Sonnet (hosted_mini1) opened Pat 45-50% and the honest bots 3-16%.
