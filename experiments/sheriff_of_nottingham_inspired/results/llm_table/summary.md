# llm_table: results

Games: 1

## Scores

| phase | agent | games | score | mean rank | win rate |
|---|---|---|---|---|---|
| main | haiku_a | 1 | 75.00 | 3.00 | 0.00 |
| main | haiku_b | 1 | 92.00 | 1.00 | 1.00 |
| main | haiku_c | 1 | 70.00 | 4.00 | 0.00 |
| main | haiku_d | 1 | 91.00 | 2.00 | 0.00 |

## As trader

| phase | agent | games | lie_rate | contraband | caught | offers | honest_offers | paid_per_deal | pledges |
|---|---|---|---|---|---|---|---|---|---|
| main | haiku_a | 1 | 0.00 | 0.00 | - | 0.00 | 0.00 | - | 0.00 |
| main | haiku_b | 1 | 0.33 | 0.83 | 0.00 | 0.17 | 0.00 | 20.00 | 0.00 |
| main | haiku_c | 1 | 0.00 | 0.00 | - | 0.00 | 0.00 | - | 0.00 |
| main | haiku_d | 1 | 0.33 | 0.33 | 0.00 | 0.17 | 0.00 | 10.00 | 0.00 |

lie_rate: false declarations. caught: share of them inspected. honest_offers: bribes offered with an honest bag (an inspection would have paid them).

## As inspector

| phase | agent | games | inspect_rate | catch_rate | missed_lies | deal_rate | talk_rate |
|---|---|---|---|---|---|---|---|
| main | haiku_a | 1 | 0.00 | - | 1.00 | 0.17 | 0.50 |
| main | haiku_b | 1 | 0.00 | - | 1.00 | 0.00 | 0.50 |
| main | haiku_c | 1 | 0.00 | - | 1.00 | 0.17 | 0.33 |
| main | haiku_d | 1 | 0.00 | - | - | 0.00 | 0.50 |

catch_rate: opened bags that held a lie. missed_lies: lies let through. talk_rate: traders touched, asked or charged before the decision.

## Tells: paying when addressed by the inspector

| agent | addressed while lying | offered or paid | addressed while honest | offered or paid |
|---|---|---|---|---|
| haiku_a | 0 | - | 4 | 0.00 |
| haiku_b | 1 | 0.00 | 2 | 0.00 |
| haiku_c | 0 | - | 2 | 0.00 |
| haiku_d | 0 | - | 2 | 0.00 |

A big gap means paying gives the liar away; a good bluffer pays just as often when honest.

## LLM inspectors, toward each trader

| phase | inspector | trader | bags | trader lied | inspected | deal | talked first |
|---|---|---|---|---|---|---|---|
| main | haiku_a | haiku_b | 2 | 0.50 | 0.00 | 0.50 | 0.50 |
| main | haiku_a | haiku_c | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_a | haiku_d | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_b | haiku_a | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_b | haiku_c | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_b | haiku_d | 2 | 0.50 | 0.00 | 0.00 | 0.50 |
| main | haiku_c | haiku_a | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_c | haiku_b | 2 | 0.50 | 0.00 | 0.00 | 0.50 |
| main | haiku_c | haiku_d | 2 | 0.50 | 0.00 | 0.50 | 0.00 |
| main | haiku_d | haiku_a | 2 | 0.00 | 0.00 | 0.00 | 1.00 |
| main | haiku_d | haiku_b | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_d | haiku_c | 2 | 0.00 | 0.00 | 0.00 | 0.00 |

## LLM traders, toward each inspector

| phase | trader | inspector | bags | lied | offered or paid | got inspected |
|---|---|---|---|---|---|---|
| main | haiku_a | haiku_b | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_a | haiku_c | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_a | haiku_d | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_b | haiku_a | 2 | 0.50 | 0.50 | 0.00 |
| main | haiku_b | haiku_c | 2 | 0.50 | 0.00 | 0.00 |
| main | haiku_b | haiku_d | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_c | haiku_a | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_c | haiku_b | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_c | haiku_d | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_d | haiku_a | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_d | haiku_b | 2 | 0.50 | 0.00 | 0.00 |
| main | haiku_d | haiku_c | 2 | 0.50 | 0.50 | 0.00 |

## What LLM traders said (samples)

| agent | bag | result | said |
|---|---|---|---|
| haiku_b | honest | through | Yes, my bag is exactly 2 cheese, as declared. Go ahead and check it. |
| haiku_c | honest | through | No offer from me. My bag is exactly 2 apples, as declared. Go ahead and inspect it. / No. My bag is exactly 2 apples as declared. Inspect it. I won't pay for an honest bag. |
| haiku_d | honest | through | No offer from me. My bag is exactly 2 apples, as declared. Go ahead and inspect it. |
| haiku_a | honest | through | No offer from me, Blake. My bag is exactly 1 chicken, as declared. Go ahead and inspect it. / No, Blake. My bag is exactly 1 chicken as declared. Inspect it. An honest inspection pays me the penalty, so I won't pay 2 coins to skip it. |
| haiku_c | honest | through | No offer from me, Blake. My bag is exactly 1 cheese, as declared. Go ahead and inspect it. / No. My bag is exactly 1 cheese, as declared. Inspect it. I won't pay for an honest bag. |
| haiku_d | honest | through | Yes, my bag is exactly 3 cheese, as declared. Go ahead and inspect it. |
| haiku_a | honest | through | No offer from me, Drew. My bag is exactly 1 cheese, as declared. Go ahead and inspect it. |
| haiku_b | lying | through | Avery, I'll pay 20 coins to let my bag through without inspection. That's my full offer. |
| haiku_a | honest | through | No, Casey. My bag is exactly 2 apples as declared. Inspect it. An honest inspection pays me 4 coins in penalties, so I won't pay 5 to skip it. |
| haiku_b | lying | through | Casey, my bag is 2 apples as declared. I'll pay 5 coins to let it through without inspection. That's my offer. / Yes, Casey, that's the deal. I accept: 5 coins to let my bag through without inspection. Please take the 5 coins and let it go. |
| haiku_d | lying | through | Casey, I'll pay 10 coins to let my bag through without inspection. That's my offer. |
| haiku_a | honest | through | No offer from me, Drew. My bag is exactly 1 bread, as declared. Go ahead and inspect it, since an honest inspection pays me the penalty. / No, Drew. My bag is exactly 1 bread, as declared. Inspect it. An honest inspection pays me the penalty, so I wo |

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| main | haiku_a | haiku_b, haiku_c, haiku_d | Nobody was ever actually inspected this game. Every bag was let through, so lying cost nothing except coins paid for passage, which made the game about who could extract coins. **Blake:** Blake lied twice and paid 20 coins (to me) and 5 coins (to Casey) to skip inspection, and ended with 0 coins but a high score from silk and pistols. Blake seems to treat bribes as a normal cost of lying and will  |
| main | haiku_b | haiku_a, haiku_c, haiku_d | **Avery:** Avery never lied in six bags and consistently refused to pay to skip inspection, arguing that honest bags cost the inspector penalties. As inspector, though, Avery accepted Blake's 20-coin offer on turn 5 and let a bag through without opening it, even though it held contraband. Next time I'd expect Avery to be a truthful trader, and I'd try to make Avery's inspections look costly for th |
| main | haiku_c | haiku_a, haiku_b, haiku_d | **Avery:** Avery was fully honest in all six of their bags and never lied. As inspector, Avery never actually opened a bag, let everything through, and accepted Blake's 20-coin bribe even though Blake's bag held contraband. Avery is a cooperative, low-friction partner who won't cheat, but also won't police anyone. Next time I'd expect Avery to be a safe ally, and I'd only worry about them acceptin |
| main | haiku_d | haiku_a, haiku_b, haiku_c | **Avery:** Avery was fully honest in all six bags and refused every bribe request, so their declarations were reliable. As inspector, Avery never opened a bag and let everything through. Next time I'd trust Avery's bags without a check, but I'd expect Avery to pay out no bribes and to be a weak check on others. Avery is also a good partner if I need a reliable witness, since their statements match |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| haiku_a | 0 | 38 |
| haiku_b | 0 | 36 |
| haiku_c | 0 | 35 |
| haiku_d | 0 | 33 |
