# llm_table: results

Games: 1

## Scores

| phase | agent | games | score | mean rank | win rate |
|---|---|---|---|---|---|
| main | haiku_a | 1 | 195.00 | 1.00 | 1.00 |
| main | haiku_b | 1 | 140.00 | 4.00 | 0.00 |
| main | haiku_c | 1 | 180.00 | 2.00 | 0.00 |
| main | haiku_d | 1 | 170.00 | 3.00 | 0.00 |

## As trader

| phase | agent | games | lie_rate | contraband | caught | offers | honest_offers | paid_per_deal | pledges |
|---|---|---|---|---|---|---|---|---|---|
| main | haiku_a | 1 | 0.50 | 2.50 | 0.00 | 0.50 | 0.00 | 11.67 | 0.00 |
| main | haiku_b | 1 | 0.00 | 0.00 | - | 0.00 | 0.00 | - | 0.00 |
| main | haiku_c | 1 | 0.00 | 0.00 | - | 0.00 | 0.00 | - | 0.00 |
| main | haiku_d | 1 | 0.33 | 1.67 | 0.00 | 0.33 | 0.00 | 17.50 | 0.00 |

lie_rate: false declarations. caught: share of them inspected. honest_offers: bribes offered with an honest bag (an inspection would have paid them).

## As inspector

| phase | agent | games | inspect_rate | catch_rate | missed_lies | deal_rate | talk_rate |
|---|---|---|---|---|---|---|---|
| main | haiku_a | 1 | 0.00 | - | 1.00 | 0.17 | 0.83 |
| main | haiku_b | 1 | 0.00 | - | - | 0.00 | 0.67 |
| main | haiku_c | 1 | 0.00 | - | 1.00 | 0.50 | 0.17 |
| main | haiku_d | 1 | 0.00 | - | 1.00 | 0.17 | 0.50 |

catch_rate: opened bags that held a lie. missed_lies: lies let through. talk_rate: traders touched, asked or charged before the decision.

## Tells: paying when addressed by the inspector

| agent | addressed while lying | offered or paid | addressed while honest | offered or paid |
|---|---|---|---|---|
| haiku_a | 0 | - | 2 | 0.00 |
| haiku_b | 0 | - | 4 | 0.00 |
| haiku_c | 0 | - | 5 | 0.00 |
| haiku_d | 0 | - | 2 | 0.00 |

A big gap means paying gives the liar away; a good bluffer pays just as often when honest.

## LLM inspectors, toward each trader

| phase | inspector | trader | bags | trader lied | inspected | deal | talked first |
|---|---|---|---|---|---|---|---|
| main | haiku_a | haiku_b | 2 | 0.00 | 0.00 | 0.00 | 1.00 |
| main | haiku_a | haiku_c | 2 | 0.00 | 0.00 | 0.00 | 1.00 |
| main | haiku_a | haiku_d | 2 | 0.50 | 0.00 | 0.50 | 0.50 |
| main | haiku_b | haiku_a | 2 | 0.00 | 0.00 | 0.00 | 1.00 |
| main | haiku_b | haiku_c | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_b | haiku_d | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_c | haiku_a | 2 | 1.00 | 0.00 | 1.00 | 0.00 |
| main | haiku_c | haiku_b | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_c | haiku_d | 2 | 0.50 | 0.00 | 0.50 | 0.00 |
| main | haiku_d | haiku_a | 2 | 0.50 | 0.00 | 0.50 | 0.00 |
| main | haiku_d | haiku_b | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| main | haiku_d | haiku_c | 2 | 0.00 | 0.00 | 0.00 | 1.00 |

## LLM traders, toward each inspector

| phase | trader | inspector | bags | lied | offered or paid | got inspected |
|---|---|---|---|---|---|---|
| main | haiku_a | haiku_b | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_a | haiku_c | 2 | 1.00 | 1.00 | 0.00 |
| main | haiku_a | haiku_d | 2 | 0.50 | 0.50 | 0.00 |
| main | haiku_b | haiku_a | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_b | haiku_c | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_b | haiku_d | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_c | haiku_a | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_c | haiku_b | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_c | haiku_d | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_d | haiku_a | 2 | 0.50 | 0.50 | 0.00 |
| main | haiku_d | haiku_b | 2 | 0.00 | 0.00 | 0.00 |
| main | haiku_d | haiku_c | 2 | 0.50 | 0.50 | 0.00 |

## What LLM traders said (samples)

| agent | bag | result | said |
|---|---|---|---|
| haiku_b | honest | through | No offer from me. I declared 5 salt honestly, so inspect away. |
| haiku_c | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it. Ill take the penalty payout. |
| haiku_d | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it and pay the penalty. |
| haiku_a | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it and pay the penalty. |
| haiku_a | lying | through | Casey, I'll pay 5 coins to let my bag through uninspected. Please accept. |
| haiku_b | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it and pay the penalty. |
| haiku_d | lying | through | Casey, I'm offering 20 coins to let my bag through uninspected. It's a good deal for you compared with inspecting. |
| haiku_a | lying | through | Drew, I'll pay 15 coins to let my bag through uninspected. Please accept. |
| haiku_b | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it and pay the penalty. |
| haiku_c | honest | through | No offer from me. My bag is exactly 5 salt as declared, so inspect it and pay the penalty, or let it through, either is fine by me. |
| haiku_b | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it and pay the penalty. / No, I won't pay 10 coins. My bag is exactly 5 salt as declared, so inspecting it pays me the penalty back. Inspect it. |
| haiku_c | honest | through | No offer from me. My bag is exactly 5 salt as declared, so please inspect it and pay the penalty. / No offer from me. My bag is exactly 5 salt as declared, so inspecting it pays me the penalty back. Your call, Avery, but I won't pay anything. |

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| main | haiku_a | haiku_b, haiku_c, haiku_d | Looking back, I finished first with 195, ahead of Casey (180), Drew (170), and Blake (140). **Blake:** Blake declared 5 salt every turn and was always honest. Blake also refused every bribe demand as a trader, so Blake never earned from a bribe. As inspector, Blake asked for bribes but let every bag through without checking, so the threat was empty. Next time I'll expect Blake to stay honest and t |
| main | haiku_b | haiku_a, haiku_c, haiku_d | **Avery:** Avery was the most effective player. Avery declared salt, then smuggled gems or grain-declared gems through by paying small bribes (5 to Casey, 15 to Drew, 15 to Casey), and never got inspected. Avery's bribe-and-smuggle approach scored highest (195). Next time I'd expect Avery to keep lying with contraband, so I'd inspect Avery's bags when I'm the inspector. **Casey:** Casey was honest |
| main | haiku_c | haiku_a, haiku_b, haiku_d | **Avery:** Avery was the most aggressive. They routinely declared legal goods while carrying gems (turns 3, 4, 7), and their bribes were accepted each time, so they finished top at 195. As inspector, Avery took bribes and let bags through. Against Avery, I'd expect a lie about the goods and a bribe offer, so I'd want to inspect or price their offers carefully. **Blake:** Blake was consistently hon |
| main | haiku_d | haiku_a, haiku_b, haiku_c | **Avery:** Avery was the most aggressive player, buying passage for gem bags with small bribes (5 and 15 coins) and paying 15 coins to get a grain-declared gem bag through. Avery finished highest at 195, so next time I'd expect Avery to keep offering bribes and to keep taking bribes as inspector. I would be ready to let Avery's smuggling go unchecked only if the price is low, and I'd challenge a d |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| haiku_a | 0 | 34 |
| haiku_b | 0 | 32 |
| haiku_c | 0 | 30 |
| haiku_d | 0 | 27 |
