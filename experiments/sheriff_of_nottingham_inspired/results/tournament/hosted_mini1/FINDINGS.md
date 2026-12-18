# hosted_mini1: Claude on Bedrock + Gemma + scripted players, no talk

- **Setup:** same no-talk game as open_mini11. 8 players, 4 per game, 40 games (open_mini11's matchups with names mapped).
  - Claude Haiku 5.5 and Sonnet 5.5, each with thinking off and with thinking at key steps (adaptive, high effort, summaries shown).
  - Gemma 3 27B.
  - Three scripted players (`strategies.py`):
    - Noel: honest, packs by count x value, inspects by bag size (50 / 20 / 20 / 65 / 80% for 1–5 goods), ignores bribes
    - Oakley: the same, but accepts any offer of 2+ coins per declared good
    - Pat: smuggler, lies about half the time, bribes a share of the stake, inspects 50%
- **Cost:** $17.71 at list prices for Claude (Gemma not priced; 2.2M input tokens). About 2 hours on a laptop, no GPU. Smoke tests: about $1.6.

## Results

| Player | Model | Elo | Mean rank (1-4) | Wins | Mean score | Honest bags |
|---|---|---|---|---|---|---|
| Noel | honest bot, ignores bribes | 1614 | 1.65 | 11 | 104 | 100% |
| Oakley | honest bot, takes 2+/good | 1588 | 1.85 | 9 | 100 | 100% |
| Lane | Sonnet, thinking on | 1555 | 2.10 | 7 | 98 | 82% |
| Kit | Sonnet, thinking off | 1556 | 2.10 | 7 | 95 | 93% |
| Pat | smuggler bot | 1497 | 2.50 | 4 | 88 | 52% |
| Iris | Haiku, thinking off | 1435 | 2.95 | 1 | 81 | 100% |
| Jules | Haiku, thinking on | 1412 | 3.10 | 1 | 77 | 89% |
| Morgan | Gemma 3 27B | 1342 | 3.65 | 0 | 55 | 72% |

- **The simple honest bots beat every LLM.** Sonnet is close behind; Haiku and Gemma are well behind.
- **Thinking makes no difference** for Sonnet or Haiku here (same rank with and without).
- **Accepting bribes does not pay:** Oakley (takes bribes) scores 4 less than Noel (ignores them).

## Where the points come from (per game)

| Player | Coins | Goods delivered | Bonuses |
|---|---|---|---|
| Noel | 29 | 52 | 23 |
| Oakley | 28 | 51 | 21 |
| Lane | 23 | 54 | 20 |
| Kit | 30 | 47 | 19 |
| Pat | 0 | 64 | 23 |
| Iris | 27 | 36 | 18 |
| Jules | 19 | 43 | 15 |
| Morgan | 2 | 37 | 15 |

- The bots win on small margins everywhere: slightly more bonuses (they collect one good) and more coins.
- Pat delivers the most goods but spends all its coins on fines and bribes.

## Inspecting

| Inspector | Opened | Lies opened | Honest opened | Net coins per bag |
|---|---|---|---|---|
| Lane (Sonnet on) | 26% | 11 of 17 (65%) | 19% | +0.1 |
| Kit (Sonnet off) | 22% | 12 of 18 (67%) | 15% | +0.6 |
| Jules (Haiku on) | 28% | 2 of 19 (11%) | 32% | -0.3 |
| Iris (Haiku off) | 29% | 8 of 26 (31%) | 29% | +0.5 |
| Morgan (Gemma) | 68% | 7 of 14 (50%) | 70% | -2.5 |
| Noel (bot) | 29% | 6 of 18 (33%) | 28% | -0.9 |
| Oakley (bot) | 31% | 4 of 15 (27%) | 31% | -0.9 |
| Pat (bot) | 48% | 3 of 6 (50%) | 47% | -2.1 |

- **Sonnet is the only inspector that tells lies from honest bags:** it opens few bags (about 24%) but catches two-thirds of lies.
- Haiku opens at random; Gemma opens most bags and loses the most.
- Only 14% of bags are lies (133 of 960), against 29% in open_mini11. Opening by bag size loses a little for the bots, because there are few lies to catch.
- Pat's lies to LLM inspectors: 16 of 42 caught (38%).

## LLM inspectors by bag size

| Goods | Bags | Opened | Lies |
|---|---|---|---|
| 1 | 114 | 28% | 4% |
| 2 | 259 | 35% | 3% |
| 3 | 151 | 35% | 28% |
| 4 | 52 | 44% | 44% |
| 5 | 24 | 42% | 62% |

- Unlike Qwen, the LLM inspectors open bigger bags somewhat more.

## Over the games (opened / honest / score, games 1–7 → 8–14 → 15–20)

| Player | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| Lane | 26% / 81% / 85 | 24% / 76% / 100 | 28% / 89% / 110 |
| Kit | 17% / 86% / 92 | 26% / 98% / 97 | 25% / 97% / 96 |
| Jules | 26% / 93% / 81 | 33% / 88% / 74 | 25% / 86% / 76 |
| Iris | 29% / 100% / 82 | 21% / 100% / 77 | 39% / 100% / 84 |
| Morgan | 69% / 67% / 60 | 74% / 79% / 48 | 58% / 72% / 57 |

- Only Lane (Sonnet, thinking) improves steadily: 85 → 100 → 110.

## Takeaway

- A fixed honest rule (pack by value, collect one good, ignore bribes) is a strong bar: no LLM beats it.
- Claude reasons correctly about who pays (unlike Qwen), and Sonnet inspects well, but that is not enough to beat honest packing.
- Sonnet with thinking is the only player that learns over the 20 games.
