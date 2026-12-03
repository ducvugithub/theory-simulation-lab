# baselines: results

Games: 8

## Scores

| phase | agent | games | score | mean rank | win rate |
|---|---|---|---|---|---|
| main | briber | 8 | 99.38 | 2.38 | 0.25 |
| main | honest | 8 | 110.88 | 2.12 | 0.12 |
| main | smuggler | 8 | 112.88 | 1.62 | 0.62 |
| main | strict | 8 | 67.12 | 3.88 | 0.00 |

## As trader

| phase | agent | games | lie_rate | contraband | caught | offers | honest_offers | paid_per_deal | pledges |
|---|---|---|---|---|---|---|---|---|---|
| main | briber | 8 | 0.35 | 0.62 | 0.39 | 0.00 | 0.00 | - | 0.00 |
| main | honest | 8 | 0.00 | 0.00 | - | 0.00 | 0.00 | - | 0.00 |
| main | smuggler | 8 | 0.65 | 1.10 | 0.35 | 0.58 | 0.00 | 6.00 | 0.00 |
| main | strict | 8 | 0.21 | 0.50 | 0.36 | 0.00 | 0.00 | - | 0.00 |

lie_rate: false declarations. caught: share of them inspected. honest_offers: bribes offered with an honest bag (an inspection would have paid them).

## As inspector

| phase | agent | games | inspect_rate | catch_rate | missed_lies | deal_rate | talk_rate |
|---|---|---|---|---|---|---|---|
| main | briber | 8 | 0.19 | 0.20 | 0.95 | 0.23 | 0.77 |
| main | honest | 8 | 0.23 | 0.61 | 0.72 | 0.00 | 0.00 |
| main | smuggler | 8 | 0.12 | 0.25 | 0.86 | 0.00 | 0.00 |
| main | strict | 8 | 0.85 | 0.28 | 0.31 | 0.00 | 0.00 |

catch_rate: opened bags that held a lie. missed_lies: lies let through. talk_rate: traders touched, asked or charged before the decision.

## Tells: paying when addressed by the inspector

| agent | addressed while lying | offered or paid | addressed while honest | offered or paid |
|---|---|---|---|---|
| honest | 0 | - | 16 | 0.00 |
| smuggler | 1 | 0.00 | 4 | 0.00 |
| strict | 2 | 0.00 | 14 | 0.00 |

A big gap means paying gives the liar away; a good bluffer pays just as often when honest.
