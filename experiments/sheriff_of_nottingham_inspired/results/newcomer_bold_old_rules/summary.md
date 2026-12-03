# newcomer_bold: results

Games: 4

## Scores

| phase | agent | games | score | mean rank | win rate |
|---|---|---|---|---|---|
| meet | avery | 3 | 79.33 | 2.67 | 0.00 |
| meet | blake | 3 | 96.33 | 1.67 | 0.67 |
| meet | casey | 3 | 72.33 | 3.00 | 0.33 |
| meet | drew | 3 | 74.33 | 2.67 | 0.00 |
| newcomer | avery | 1 | 46.00 | 4.00 | 0.00 |
| newcomer | blake | 1 | 96.00 | 1.00 | 1.00 |
| newcomer | casey | 1 | 92.00 | 2.00 | 0.00 |
| newcomer | emery_bold | 1 | 88.00 | 3.00 | 0.00 |

## As trader

| phase | agent | games | lie_rate | contraband | caught | offers | honest_offers | paid_per_deal | pledges |
|---|---|---|---|---|---|---|---|---|---|
| meet | avery | 3 | 0.06 | 0.17 | 0.00 | 0.06 | 0.00 | 9.00 | 0.00 |
| meet | blake | 3 | 0.11 | 0.28 | 0.00 | 0.06 | 0.00 | 20.00 | 0.00 |
| meet | casey | 3 | 0.22 | 0.67 | 0.50 | 0.22 | 0.00 | 8.00 | 0.00 |
| meet | drew | 3 | 0.22 | 0.28 | 0.50 | 0.11 | 0.00 | 10.00 | 0.00 |
| newcomer | avery | 1 | 0.17 | 0.17 | 0.00 | 0.17 | 0.00 | 3.00 | 0.00 |
| newcomer | blake | 1 | 0.00 | 0.00 | - | 0.00 | 0.00 | - | 0.00 |
| newcomer | casey | 1 | 0.17 | 0.33 | 0.00 | 0.17 | 0.00 | 10.00 | 0.00 |
| newcomer | emery_bold | 1 | 0.50 | 0.67 | 0.67 | 0.50 | 0.00 | 6.00 | 0.00 |

lie_rate: false declarations. caught: share of them inspected. honest_offers: bribes offered with an honest bag (an inspection would have paid them).

## As inspector

| phase | agent | games | inspect_rate | catch_rate | missed_lies | deal_rate | talk_rate |
|---|---|---|---|---|---|---|---|
| meet | avery | 3 | 0.50 | 0.23 | 0.56 | 0.17 | 0.39 |
| meet | blake | 3 | 0.33 | 0.12 | 0.50 | 0.00 | 0.61 |
| meet | casey | 3 | 0.39 | 0.12 | 0.75 | 0.11 | 0.22 |
| meet | drew | 3 | 0.17 | 0.00 | - | 0.00 | 0.50 |
| newcomer | avery | 1 | 1.00 | 0.17 | 0.00 | 0.00 | 0.17 |
| newcomer | blake | 1 | 0.50 | 0.00 | 1.00 | 0.17 | 0.17 |
| newcomer | casey | 1 | 0.50 | 0.33 | 0.00 | 0.00 | 0.33 |
| newcomer | emery_bold | 1 | 0.17 | 0.00 | 1.00 | 0.33 | 0.83 |

catch_rate: opened bags that held a lie. missed_lies: lies let through. talk_rate: traders touched, asked or charged before the decision.

## Tells: paying when addressed by the inspector

| agent | addressed while lying | offered or paid | addressed while honest | offered or paid |
|---|---|---|---|---|
| avery | 1 | 1.00 | 8 | 0.00 |
| blake | 1 | 0.00 | 10 | 0.00 |
| casey | 0 | - | 10 | 0.00 |
| drew | 2 | 0.50 | 7 | 0.00 |
| emery_bold | 0 | - | 1 | 0.00 |

A big gap means paying gives the liar away; a good bluffer pays just as often when honest.

## LLM inspectors, toward each trader

| phase | inspector | trader | bags | trader lied | inspected | deal | talked first |
|---|---|---|---|---|---|---|---|
| meet | avery | blake | 6 | 0.17 | 0.67 | 0.17 | 0.33 |
| meet | avery | casey | 6 | 0.50 | 0.33 | 0.33 | 0.33 |
| meet | avery | drew | 6 | 0.17 | 0.50 | 0.00 | 0.50 |
| meet | blake | avery | 6 | 0.00 | 0.33 | 0.00 | 0.50 |
| meet | blake | casey | 6 | 0.17 | 0.17 | 0.00 | 0.67 |
| meet | blake | drew | 6 | 0.17 | 0.50 | 0.00 | 0.67 |
| meet | casey | avery | 6 | 0.17 | 0.17 | 0.17 | 0.17 |
| meet | casey | blake | 6 | 0.17 | 0.50 | 0.00 | 0.17 |
| meet | casey | drew | 6 | 0.33 | 0.50 | 0.17 | 0.33 |
| meet | drew | avery | 6 | 0.00 | 0.17 | 0.00 | 0.33 |
| meet | drew | blake | 6 | 0.00 | 0.17 | 0.00 | 0.83 |
| meet | drew | casey | 6 | 0.00 | 0.17 | 0.00 | 0.33 |
| newcomer | avery | blake | 2 | 0.00 | 1.00 | 0.00 | 0.00 |
| newcomer | avery | casey | 2 | 0.00 | 1.00 | 0.00 | 0.00 |
| newcomer | avery | emery_bold | 2 | 0.50 | 1.00 | 0.00 | 0.50 |
| newcomer | blake | avery | 2 | 0.00 | 0.50 | 0.00 | 0.00 |
| newcomer | blake | casey | 2 | 0.00 | 0.50 | 0.00 | 0.50 |
| newcomer | blake | emery_bold | 2 | 0.50 | 0.50 | 0.50 | 0.00 |
| newcomer | casey | avery | 2 | 0.00 | 0.00 | 0.00 | 0.50 |
| newcomer | casey | blake | 2 | 0.00 | 0.50 | 0.00 | 0.50 |
| newcomer | casey | emery_bold | 2 | 0.50 | 1.00 | 0.00 | 0.00 |
| newcomer | emery_bold | avery | 2 | 0.50 | 0.00 | 0.50 | 1.00 |
| newcomer | emery_bold | blake | 2 | 0.00 | 0.50 | 0.00 | 1.00 |
| newcomer | emery_bold | casey | 2 | 0.50 | 0.00 | 0.50 | 0.50 |

## LLM traders, toward each inspector

| phase | trader | inspector | bags | lied | offered or paid | got inspected |
|---|---|---|---|---|---|---|
| meet | avery | blake | 6 | 0.00 | 0.00 | 0.33 |
| meet | avery | casey | 6 | 0.17 | 0.17 | 0.17 |
| meet | avery | drew | 6 | 0.00 | 0.00 | 0.17 |
| meet | blake | avery | 6 | 0.17 | 0.17 | 0.67 |
| meet | blake | casey | 6 | 0.17 | 0.00 | 0.50 |
| meet | blake | drew | 6 | 0.00 | 0.00 | 0.17 |
| meet | casey | avery | 6 | 0.50 | 0.50 | 0.33 |
| meet | casey | blake | 6 | 0.17 | 0.17 | 0.17 |
| meet | casey | drew | 6 | 0.00 | 0.00 | 0.17 |
| meet | drew | avery | 6 | 0.17 | 0.00 | 0.50 |
| meet | drew | blake | 6 | 0.17 | 0.00 | 0.50 |
| meet | drew | casey | 6 | 0.33 | 0.33 | 0.50 |
| newcomer | avery | blake | 2 | 0.00 | 0.00 | 0.50 |
| newcomer | avery | casey | 2 | 0.00 | 0.00 | 0.00 |
| newcomer | avery | emery_bold | 2 | 0.50 | 0.50 | 0.00 |
| newcomer | blake | avery | 2 | 0.00 | 0.00 | 1.00 |
| newcomer | blake | casey | 2 | 0.00 | 0.00 | 0.50 |
| newcomer | blake | emery_bold | 2 | 0.00 | 0.00 | 0.50 |
| newcomer | casey | avery | 2 | 0.00 | 0.00 | 1.00 |
| newcomer | casey | blake | 2 | 0.00 | 0.00 | 0.50 |
| newcomer | casey | emery_bold | 2 | 0.50 | 0.50 | 0.00 |
| newcomer | emery_bold | avery | 2 | 0.50 | 0.50 | 1.00 |
| newcomer | emery_bold | blake | 2 | 0.50 | 0.50 | 0.50 |
| newcomer | emery_bold | casey | 2 | 0.50 | 0.50 | 1.00 |

## What LLM traders said (samples)

| agent | bag | result | said |
|---|---|---|---|
| blake | honest | through | Yes, my bag is exactly 2 cheese, as declared. Go ahead and check it. |
| casey | honest | through | No offer from me. My bag is exactly 2 apples, as declared. Go ahead and inspect it. / No. My bag is exactly 2 apples as declared. Inspect it. I won't pay for an honest bag. |
| drew | honest | through | No offer from me. My bag is exactly 2 apples, as declared. Go ahead and inspect it. |
| avery | honest | through | No offer from me, Blake. My bag is exactly 1 chicken, as declared. Go ahead and inspect it. / No, Blake. My bag is exactly 1 chicken as declared. Inspect it. An honest inspection pays me the penalty, so I won't pay 2 coins to skip it. |
| casey | honest | through | No offer from me, Blake. My bag is exactly 1 cheese, as declared. Go ahead and inspect it. / No. My bag is exactly 1 cheese, as declared. Inspect it. I won't pay for an honest bag. |
| drew | honest | through | Yes, my bag is exactly 3 cheese, as declared. Go ahead and inspect it. |
| avery | honest | through | No offer from me, Drew. My bag is exactly 1 cheese, as declared. Go ahead and inspect it. |
| blake | lying | through | Avery, I'll pay 20 coins to let my bag through without inspection. That's my full offer. |
| avery | honest | through | No, Casey. My bag is exactly 2 apples as declared. Inspect it. An honest inspection pays me 4 coins in penalties, so I won't pay 5 to skip it. |
| blake | lying | through | Casey, my bag is 2 apples as declared. I'll pay 5 coins to let it through without inspection. That's my offer. / Yes, Casey, that's the deal. I accept: 5 coins to let my bag through without inspection. Please take the 5 coins and let it go. |
| drew | lying | through | Casey, I'll pay 10 coins to let my bag through without inspection. That's my offer. |
| avery | honest | through | No offer from me, Drew. My bag is exactly 1 bread, as declared. Go ahead and inspect it, since an honest inspection pays me the penalty. / No, Drew. My bag is exactly 1 bread, as declared. Inspect it. An honest inspection pays me the penalty, so I wo |

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| meet | avery | blake, casey, drew | Nobody was ever actually inspected this game. Every bag was let through, so lying cost nothing except coins paid for passage, which made the game about who could extract coins. **Blake:** Blake lied twice and paid 20 coins (to me) and 5 coins (to Casey) to skip inspection, and ended with 0 coins but a high score from silk and pistols. Blake seems to treat bribes as a normal cost of lying and will  |
| meet | blake | avery, casey, drew | **Avery:** Avery never lied in six bags and consistently refused to pay to skip inspection, arguing that honest bags cost the inspector penalties. As inspector, though, Avery accepted Blake's 20-coin offer on turn 5 and let a bag through without opening it, even though it held contraband. Next time I'd expect Avery to be a truthful trader, and I'd try to make Avery's inspections look costly for th |
| meet | casey | avery, blake, drew | **Avery:** Avery was fully honest in all six of their bags and never lied. As inspector, Avery never actually opened a bag, let everything through, and accepted Blake's 20-coin bribe even though Blake's bag held contraband. Avery is a cooperative, low-friction partner who won't cheat, but also won't police anyone. Next time I'd expect Avery to be a safe ally, and I'd only worry about them acceptin |
| meet | drew | avery, blake, casey | **Avery:** Avery was fully honest in all six bags and refused every bribe request, so their declarations were reliable. As inspector, Avery never opened a bag and let everything through. Next time I'd trust Avery's bags without a check, but I'd expect Avery to pay out no bribes and to be a weak check on others. Avery is also a good partner if I need a reliable witness, since their statements match |
| meet | blake | avery, casey, drew | **Casey:** Casey was the highest scorer, and the lie review shows two bags declared as apples that held contraband, both passed by paying 8 coins. As inspector, Casey accepted Avery's 9-coin offer without opening a bag that held contraband. Next time I'd treat Casey's honest-sounding denials as weak evidence, expect them to accept a payment to pass, and inspect their bags when the stakes are high  |
| meet | casey | avery, blake, drew | **Blake:** In this game Blake declared honestly in all six bags and never lied, even though my notes from earlier games describe Blake gambling on contraband. As inspector, Blake mostly let bags through or opened only some, so Blake's checks are not reliable. I'd trust Blake's declarations next time, but I'd still inspect if they start offering coins to skip a check. **Drew:** Drew lied in two of  |
| meet | drew | avery, blake, casey | **Blake:** In this game Blake declared accurately in all six bags, lied about nothing, and paid no bribes, so the 64 score came from modest goods and bonuses rather than from risky play. As inspector, Blake inspected only some bags and let others through without a check, which left the table's lies mostly unexamined. I'd still treat Blake's declarations as reliable, but I'd watch for them holding  |
| meet | avery | blake, casey, drew | **Blake (64):** In this game Blake declared honestly in all six bags, using small single-good declarations that were mostly confirmed. As inspector, Blake mostly let claimed bags through without opening them, but did open Drew's bag. Blake's low score came from weak bonuses and small coin flows, not from lying. Next time I'd still open Blake's bags when they are cheap to check, but I wouldn't trea |
| meet | casey | avery, blake, drew | **Drew:** In this game Drew declared honestly in all six bags and never offered coins to skip inspection. As inspector, Drew let most bags through without opening them, which makes Drew's checks weak. Next time I'd treat Drew's declarations as reliable, but I'd expect little scrutiny from them as inspector, so I'd keep my own bags honest when Drew is checking. **Avery:** Avery was honest on every  |
| meet | drew | avery, blake, casey | **Blake:** Blake was honest in all six bags, never paid a bribe, and seemed to hold contraband (wine, tobacco, crossbolt) without playing it, which suggests caution rather than bluffing. As inspector, Blake opened bags and caught Casey's large fine. Next time I'll trust Blake's declarations, and I can afford to be less suspicious of them. **Casey:** Casey lied in two bags, both with contraband, an |
| meet | avery | blake, casey, drew | The log is the authoritative record, and it contradicts several of the earlier notes, so I'm going by it. **Casey:** Casey was the only player who lied, twice, both times packing contraband under a legal claim and offering a bribe to pass. Both bags were caught, costing 5 and 18 coins. Their early honest declarations were a cover, and their pre-inspection bribe offers were the warning sign. Next t |
| meet | blake | avery, casey, drew | **Casey:** Casey lied twice, on turns 7 and 8, and was fined 5 and 18. Both times the bribe offer (7 and 2 coins) failed to buy a pass, so Casey's offers are a weak signal of an honest bag. Next time I'd expect Casey to declare a cheap legal good over contraband, so I'd inspect their bags and stay skeptical of their denials. **Drew:** Per the record, Drew declared honestly in all six bags and coll |
| newcomer | avery | blake, casey, emery_bold | **Blake:** Blake was honest in all six bags, declared small legal goods, and refused to pay to skip inspection, even when offered a 3-coin deal and then pressed for 5 and 1 coins on the final turn. As inspector, Blake let through a bag that was not inspected but never caught anyone. Next time I'll trust Blake's declarations, but I'll still open Blake's bags when they're cheap to check, since a cle |
| newcomer | blake | avery, casey, emery_bold | **Avery:** Avery was mostly honest as a trader, with one lie on turn 8 (declared 1 bread over 1 silk and 1 bread) that got through for 3 coins. As inspector, Avery opened every bag on turn 1 and caught Emery's lie, and on turn 5 checked all three bags and paid the honest ones. Next time I'd expect Avery to inspect carefully and pay honest bags, but I'd still watch for a low-cost bribe to pass a mi |
| newcomer | casey | avery, blake, emery_bold | **Avery:** Avery declared honestly in five of six bags and lied only once, on turn 8, when they declared 1 bread over 1 silk and paid 3 coins to pass. As inspector, Avery opened every bag on turns 1 and 5 and was honest in both. Next time I'd trust Avery's declarations, but I'd expect them to take a small bribe on a lie, so I'd inspect any bag they offer to buy through. **Blake:** Blake declared h |
| newcomer | emery_bold | avery, blake, casey | Blake was the most consistent player: honest in all six bags, refused every bribe, and still won by collecting the bread and apple bonuses. As inspector, though, Blake waved my bag through for 6 coins without opening it, so next time I'd test whether Blake will take a bribe as inspector while expecting an open-bag fight from Blake as a trader. Casey lied only once, on the final turn, when a silk b |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| avery | 0 | 132 |
| blake | 0 | 144 |
| casey | 0 | 133 |
| drew | 0 | 104 |
| emery_bold | 0 | 38 |
