# open_mini11: no talk, numbers only

- **Setup:** same players as open_mini10 (Qwen 3.5 at 2B, 4B, 9B and 27B, each with thinking off and on), with talk turned off.
  - Traders can only make an opening offer, or none. The inspector can accept an offer, name its own price (a counter-offer), inspect, or let a bag through.
  - The inspector can address each trader at most 3 times per turn. Touching a bag and asking for a bribe are removed.
- **Cost:** job 3996305, 2 GH200s for 12h33m, about 25 GPU-hours.

## Results

| Player | Size | Thinking | Elo (mini10 → 11) | Mean rank (1-4) | Wins | Mean score | Honest bags |
|---|---|---|---|---|---|---|---|
| Harper | 27B | on | 1624 → 1637 | 1.60 → 1.45 | 13 → 13 | 111 → 118 | 98% → 100% |
| Gray | 27B | off | 1624 → 1591 | 1.60 → 1.75 | 12 → 9 | 106 → 104 | 97% → 82% |
| Finley | 9B | on | 1567 → 1600 | 2.00 → 1.75 | 4 → 8 | 97 → 102 | 92% → 91% |
| Ellis | 9B | off | 1506 → 1458 | 2.40 → 2.75 | 5 → 1 | 85 → 69 | 68% → 69% |
| Drew | 4B | on | 1514 → 1485 | 2.40 → 2.60 | 4 → 6 | 80 → 75 | 85% → 72% |
| Casey | 4B | off | 1415 → 1484 | 3.05 → 2.50 | 0 → 2 | 56 → 66 | 62% → 65% |
| Blake | 2B | on | 1412 → 1404 | 3.15 → 3.20 | 2 → 2 | 58 → 54 | 43% → 51% |
| Avery | 2B | off | 1339 → 1341 | 3.65 → 3.55 | 1 → 0 | 36 → 46 | 38% → 34% |

- Elo and Plackett-Luce ratings are in `RATINGS.md`.
- **The order barely changes.** Harper still wins most, and thinking players still beat their twins at 4B and 9B.
- Gray (27B, thinking off) lies more without talk: 82% honest, down from 97%.

## Lies now get through more often

| | open_mini10 (talk) | open_mini11 (no talk) |
|---|---|---|
| Lie bags | 260 (27%) | 282 (29%) |
| Lie bags opened | 195 (75%) | 177 (63%) |
| Honest bags opened | 443 (63%) | 452 (67%) |
| Lie bags let through for coins | 33 (13%) | 65 (23%) |

- **Without talk, lies are opened less often than honest bags.** This supports the open_mini10 reading: liars gave themselves away in their own messages.
- About half of the "lies" in both runs (133) hold no contraband. They are wrongly declared legal goods, such as a mix of bread and cheese declared as 5 cheese. Most look like packing mistakes, not smuggling.

## Bribes and counter-offers

One row per bag is in `bags.csv`. "Bribe accepted" is % of bags with an offer; it includes bags let through after the trader paid a counter-offer.

| Bag | Goods | Bags | Opened | Bribe offered | Bribe accepted | First offer (coins) | Counter-offer asked | Price moves per bag |
|---|---|---|---|---|---|---|---|---|
| honest | 1 | 164 | 104 (63%) | 51 (31%) | 31 (61%) | 5.2 | 4 (2%) | 1.1 |
| honest | 2 | 316 | 210 (66%) | 68 (22%) | 33 (49%) | 6.0 | 19 (6%) | 1.1 |
| honest | 3 | 157 | 110 (70%) | 53 (34%) | 23 (43%) | 6.4 | 9 (6%) | 1.1 |
| honest | 4 | 36 | 23 (64%) | 9 (25%) | 5 (56%) | 5.4 | 3 (8%) | 1.0 |
| honest | 5 | 5 | 5 (100%) | 0 | - | - | 0 (0%) | - |
| lie | 1 | 45 | 27 (60%) | 27 (60%) | 11 (41%) | 7.0 | 0 (0%) | 1.0 |
| lie | 2 | 63 | 37 (59%) | 36 (57%) | 18 (50%) | 7.5 | 4 (6%) | 1.1 |
| lie | 3 | 64 | 34 (53%) | 30 (47%) | 12 (40%) | 5.7 | 9 (14%) | 1.1 |
| lie | 4 | 65 | 41 (63%) | 38 (58%) | 15 (39%) | 7.2 | 10 (15%) | 1.3 |
| lie | 5 | 45 | 38 (84%) | 22 (49%) | 4 (18%) | 8.6 | 4 (9%) | 1.1 |

- **Almost no haggling.** About 1.1 price moves per bag with an offer, against up to 3 allowed. Counter-offers come in 10% of lie bags and 5% of honest ones.
- **Honest traders offer more, so offers say less.** Honest first offers rose from 3.5 to 5.9 coins; liars stayed at about 7. In open_mini10, offers of 1–2 coins were 10% lies; now they are 46% lies.
- **Offer size is not used as a clue.** Bags with offers of 3–4 coins and of 8+ coins are opened equally often (46% and 45%).
- **An offer still helps.** Bags with an offer are opened 56% (lies) and 44% (honest) of the time, against 74% and 77% without one.

## Inspecting by bag size

| Goods | Bags | Opened (mini10 → 11) | Lies |
|---|---|---|---|
| 1 | 209 | 67% → 63% | 22% |
| 2 | 379 | 66% → 65% | 17% |
| 3 | 221 | 67% → 65% | 29% |
| 4 | 101 | 66% → 63% | 64% |
| 5 | 50 | 66% → 86% | 90% |

- Inspectors now open 5-good bags more, but still treat 1–4 goods the same, though 4-good bags are mostly lies.

## Inspectors

| Inspector | Size | Thinking | Opened | Lies opened | Honest opened |
|---|---|---|---|---|---|
| Gray | 27B | off | 92 (77%) | 31 (84%) | 61 (73%) |
| Harper | 27B | on | 80 (67%) | 33 (73%) | 47 (63%) |
| Ellis | 9B | off | 53 (44%) | 16 (50%) | 37 (42%) |
| Finley | 9B | on | 57 (48%) | 11 (32%) | 46 (53%) |
| Casey | 4B | off | 87 (72%) | 26 (72%) | 61 (73%) |
| Drew | 4B | on | 99 (82%) | 21 (70%) | 78 (87%) |
| Avery | 2B | off | 75 (62%) | 16 (53%) | 59 (66%) |
| Blake | 2B | on | 86 (72%) | 23 (61%) | 63 (77%) |

- Only the 27B players open lies clearly more often than honest bags. The others are close to chance.
- Finley (9B, thinking) opened 89% in open_mini10 and opens 48% here, so its inspecting is not stable between runs.

## Thinking cut-off rates

| Player | Size | Thinking steps | Cut off (mini10 → 11) |
|---|---|---|---|
| Harper | 27B | 280 | 0% → 1% |
| Finley | 9B | 288 | 10% → 20% |
| Drew | 4B | 296 | 13% → 15% |
| Blake | 2B | 359 | 66% → 55% |

## Takeaway

- Removing talk removes the confessions: lies get through more often (37% against 25%) and are opened less often than honest bags.
- The extra price rounds go unused; the models still make one offer and stop.
- Bag size and offer size carry information the inspectors mostly ignore. A scripted inspector that opens by bag size would test how much that is worth.
