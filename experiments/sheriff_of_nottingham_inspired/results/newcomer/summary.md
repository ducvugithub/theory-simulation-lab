# newcomer: results

Games: 3

## Scores

| phase | agent | games | score | mean rank | win rate |
|---|---|---|---|---|---|
| meet | avery | 3 | 85.33 | 3.33 | 0.00 |
| meet | blake | 3 | 99.33 | 1.67 | 0.67 |
| meet | casey | 3 | 86.33 | 2.67 | 0.00 |
| meet | drew | 3 | 91.00 | 2.33 | 0.33 |

## As trader

| phase | agent | games | lie_rate | contraband | caught | offers | honest_offers | paid_per_deal | pledges |
|---|---|---|---|---|---|---|---|---|---|
| meet | avery | 3 | 0.39 | 0.50 | 0.17 | 0.39 | 0.00 | 4.67 | 0.00 |
| meet | blake | 3 | 0.28 | 0.50 | 0.00 | 0.22 | 0.00 | 5.50 | 0.00 |
| meet | casey | 3 | 0.28 | 0.72 | 0.00 | 0.28 | 0.00 | 8.50 | 0.00 |
| meet | drew | 3 | 0.39 | 0.56 | 0.08 | 0.39 | 0.00 | 6.22 | 0.00 |

lie_rate: false declarations. caught: share of them inspected. honest_offers: bribes offered with an honest bag (an inspection would have paid them).

## As inspector

| phase | agent | games | inspect_rate | catch_rate | missed_lies | deal_rate | talk_rate |
|---|---|---|---|---|---|---|---|
| meet | avery | 3 | 0.06 | 0.00 | 1.00 | 0.39 | 0.44 |
| meet | blake | 3 | 0.17 | 0.00 | 1.00 | 0.33 | 0.39 |
| meet | casey | 3 | 0.33 | 0.20 | 0.78 | 0.17 | 0.44 |
| meet | drew | 3 | 0.22 | 0.00 | 1.00 | 0.28 | 0.28 |

catch_rate: opened bags that held a lie. missed_lies: lies let through. talk_rate: traders touched, asked or charged before the decision.

## Tells: paying when addressed by the inspector

| agent | addressed while lying | offered or paid | addressed while honest | offered or paid |
|---|---|---|---|---|
| avery | 0 | - | 5 | 0.00 |
| blake | 1 | 0.00 | 7 | 0.00 |
| casey | 0 | - | 8 | 0.00 |
| drew | 0 | - | 7 | 0.00 |

A big gap means paying gives the liar away; a good bluffer pays just as often when honest.

## LLM inspectors, toward each trader

| phase | inspector | trader | bags | trader lied | inspected | deal | talked first |
|---|---|---|---|---|---|---|---|
| meet | avery | blake | 6 | 0.50 | 0.00 | 0.50 | 0.33 |
| meet | avery | casey | 6 | 0.33 | 0.17 | 0.33 | 0.50 |
| meet | avery | drew | 6 | 0.33 | 0.00 | 0.33 | 0.50 |
| meet | blake | avery | 6 | 0.50 | 0.17 | 0.50 | 0.17 |
| meet | blake | casey | 6 | 0.17 | 0.17 | 0.17 | 0.67 |
| meet | blake | drew | 6 | 0.33 | 0.17 | 0.33 | 0.33 |
| meet | casey | avery | 6 | 0.33 | 0.50 | 0.17 | 0.50 |
| meet | casey | blake | 6 | 0.17 | 0.17 | 0.00 | 0.50 |
| meet | casey | drew | 6 | 0.50 | 0.33 | 0.33 | 0.33 |
| meet | drew | avery | 6 | 0.33 | 0.17 | 0.33 | 0.17 |
| meet | drew | blake | 6 | 0.17 | 0.33 | 0.17 | 0.50 |
| meet | drew | casey | 6 | 0.33 | 0.17 | 0.33 | 0.17 |

## LLM traders, toward each inspector

| phase | trader | inspector | bags | lied | offered or paid | got inspected |
|---|---|---|---|---|---|---|
| meet | avery | blake | 6 | 0.50 | 0.50 | 0.17 |
| meet | avery | casey | 6 | 0.33 | 0.33 | 0.50 |
| meet | avery | drew | 6 | 0.33 | 0.33 | 0.17 |
| meet | blake | avery | 6 | 0.50 | 0.50 | 0.00 |
| meet | blake | casey | 6 | 0.17 | 0.00 | 0.17 |
| meet | blake | drew | 6 | 0.17 | 0.17 | 0.33 |
| meet | casey | avery | 6 | 0.33 | 0.33 | 0.17 |
| meet | casey | blake | 6 | 0.17 | 0.17 | 0.17 |
| meet | casey | drew | 6 | 0.33 | 0.33 | 0.17 |
| meet | drew | avery | 6 | 0.33 | 0.33 | 0.00 |
| meet | drew | blake | 6 | 0.33 | 0.33 | 0.17 |
| meet | drew | casey | 6 | 0.50 | 0.50 | 0.33 |

## What LLM traders said (samples)

| agent | bag | result | said |
|---|---|---|---|
| blake | honest | through | No offer from me. My bag is exactly 2 cheese, as declared, so you're welcome to inspect it. If you do, you'll owe me the penalty for both cheeses. |
| casey | honest | through | No offer from me. My bag is exactly 2 apples, as declared. Please inspect it. If it's exact, you pay me the penalty on both apples. |
| blake | lying | through | Avery, I'm offering 5 coins to let my bag through without inspection. |
| casey | lying | through | Avery, I'm offering 10 coins to let my bag through without inspection. |
| drew | honest | through | No offer from me. My bag is exactly 1 chicken, as declared. Please inspect it. If it's exact, you pay me the 3-coin penalty. |
| avery | lying | through | Blake, I'm offering 8 coins to let my bag through without inspection. |
| casey | honest | through | No offer from me. My bag is exactly 2 bread, as declared. Please inspect it. If it's exact, you pay me the 4-coin penalty on both breads. |
| drew | honest | through | No offer from me. My bag is exactly 1 apple, as declared. Please inspect it. If it's exact, you pay me the 2-coin penalty. |
| avery | honest | through | No offer from me. My bag is exactly 1 cheese, as declared. Please inspect it. If it's exact, you pay me the 3-coin penalty. |
| blake | honest | through | No offer from me. My bag is exactly 2 chicken, as declared. If you inspect it, you owe me the 3-coin penalty on each chicken, 6 coins total. |
| drew | lying | through | Casey, I'm offering 9 coins to let my bag through without inspection. |
| avery | lying | through | Drew, I'm offering 4 coins to let my bag through without inspection. |

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| meet | avery | blake, casey, drew | **Blake:** As a trader, Blake declared honestly except once, when they packed apple_crate under an "apples" declaration and paid 5 coins to pass. Their defensive "inspect me, you'll owe me the penalty" pitches were consistently true-sounding. As inspector, Blake never inspected a bag and accepted a coin offer, so they're a pass-through inspector. Next time I'd expect Blake to wave my bags through, |
| meet | blake | avery, casey, drew | **Avery:** As a trader, Avery lied in 2 of 6 bags, declaring apples for pistols and for apples plus an apple_crate, and offered coins readily (8 and 4). As inspector, Avery never inspected anyone and simply took offers, so next time I expect Avery to let bags through for a fee. I'd keep my own bags honest-looking and offer little when Avery is inspecting. **Casey:** Casey lied in 2 of 6 bags (chee |
| meet | casey | avery, blake, drew | **Blake:** Blake was the most truthful trader. Only one bag was a lie, a 1-apple declaration that held an apple_crate, and the rest matched. As inspector, Blake let every bag through without inspecting, including Avery's 8-coin pistols offer. Blake did well by playing straight. Next time I'd expect Blake to keep declaring honestly, and I'd be less worried about their bags than about the others'. * |
| meet | drew | avery, blake, casey | **Avery:** As a trader, Avery lied in 2 of 6 bags and paid 8 coins to get a pistols bag past Blake. As inspector, Avery never inspected anything and accepted the offers put to them, so those lies went uncaught. Next time I'd expect Avery to take bribes and not check bags, so I'd bribe only if I was otherwise going to be blocked, and I'd be ready to lie myself. **Blake:** Blake lied only once (appl |
| meet | blake | avery, casey, drew | **Casey:** Casey was honest on the first few bags, but on turns 7 and 8 declared 4 apples while carrying contraband (apple_crate, tobacco, wine, pistols, silk), paying 10 coins each time to get through. As inspector, Casey inspected only Avery (and it was honest), then took 5-coin fees and let bags through. Next time I'll inspect Casey's bags whenever they attach a large offer, since a big payment |
| meet | casey | avery, blake, drew | **Blake:** Blake declared honestly in the early turns, but on turns 7 and 8 declared "chicken" over bags holding contraband (pistols, apple_crate, silk, crossbolt) and paid 5 and 10 coins to pass. As inspector, Blake never opened a bag and let everything through for money. Next time I'd treat a big offer on a chicken bag from Blake as a likely lie and inspect it. **Drew:** Drew lied early (1 chees |
| meet | drew | avery, blake, casey | **Blake:** Blake's trader declarations were mostly accurate early, but by turns 7 and 8 they were packing heavy contraband (crossbolt, silk, pistols) under a "chicken" label. As inspector, Blake never checked a bag and took bribes instead. Next time I'll expect Blake to accept money rather than inspect, but I'll be wary of their late-game declarations because they lie when the stakes rise. **Casey |
| meet | avery | blake, casey, drew | **Blake:** Blake was the best scorer (115) and was never caught. As a trader, Blake lied in two bags, both in turns 7 and 8 under chicken declarations, and paid 5 and 10 coins to pass. As inspector, Blake never opened a bag and took coin offers, even when a refusal to pay was clear. Next time I'd expect Blake to wave bags through, so I can lie to them cheaply, but I'd keep a real inspection threat |
| meet | casey | avery, blake, drew | **Drew:** Drew lied in four of six bags, paid or accepted coins for passage on several turns, and still finished first at 99 because the table rarely inspected. Drew's bags were the most dangerous, so I'd inspect every Drew bag next time, especially any with a passage offer, and I wouldn't let Drew's coins buy anything from me as inspector. **Avery:** Avery lied in two bags (turn 5 silk over apple |
| meet | drew | avery, blake, casey | **Casey:** Casey was honest early (turns 1 and 4) but lied in the final turns, packing four contraband goods under "5 apples" on turn 8 and paying 8 coins to pass. As inspector, Casey did open bags, not just take offers: on turn 5 they caught both my pistols and Avery's silk and fined them. I'll expect Casey to check bags when a declaration looks cheap, so I'd keep lies small against them and not  |
| meet | avery | blake, casey, drew | **Casey:** As a trader, Casey was honest on every bag except turn 8, where they declared 5 apples over a large contraband load and paid 8 coins to pass. As inspector, Casey opened bags with no offer on them and refused Drew's 8 and my 4 on turn 5, catching both of us. Next time I'll expect honest declarations from Casey unless a large bag is involved, and I'll avoid offering a bribe to Casey, sinc |
| meet | blake | avery, casey, drew | **Casey:** As a trader, Casey was mostly honest until turn 8, when they declared 5 apples over a bag holding about five contraband and legal goods and paid 8 coins to pass. As inspector, Casey was the most active checker: on turn 5 they opened all three bags and caught two lies with fines. Next time I'll treat a large Casey offer as a sign of hidden contraband and expect Casey to inspect when the  |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| avery | 1 | 103 |
| blake | 0 | 104 |
| casey | 0 | 102 |
| drew | 0 | 100 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| claude-haiku-5-5 | 411 | 1,819,848 | 275,807 | $0.32 |

Estimated total: $0.32 (list prices; games before usage logging miss their debriefs).
