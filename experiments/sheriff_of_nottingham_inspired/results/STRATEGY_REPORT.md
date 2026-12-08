# Strategic thinking: preliminary report

Judge: Claude Haiku 5.5 (effort low), 1084 moves tagged, 4,267,773 input / 533,340 output tokens, $0.69.

## 1. Data

| Setting | Games | Moves | Tagged | Bags | Lies |
|---|---|---|---|---|---|
| plain (Haiku medium) | 4 | 543 | 451 | 96 | 33% (32/96) |
| planning (Haiku medium + plan steps) | 4 | 508 | 426 | 96 | 7% (7/96) |
| xhigh (Haiku effort xhigh) | 1 | 207 | 207 | 24 | 42% (10/24) |

- plain: games 1-3 of `newcomer` and game 4A of `newcomer_bold`; planning: `newcomer_think`; xhigh: `newcomer_xhigh` (1 game).
- xhigh was played after two rule-text fixes (fines go to the inspector; touching shows nothing) and a neutral opening prompt; the others before.
- plain moves carry one or two sentences of reasoning; xhigh moves carry thinking summaries; planning moves carry the plan answers. Longer text gives the judge more to tag, so levels and factors are higher there partly for that reason.

## 2. Kinds of strategic thinking

Share of decision moves (pack, opening, answer, inspect) whose text shows each kind.

**Traders**

| Level | plain | planning | xhigh |
|---|---|---|---|
| **payoff_math**: computes or compares coins, penalties, worth or expected value | 70% (136/193) | 60% (115/193) | 94% (89/95) |
| **predicts_others**: predicts what another player will do | 18% (34/193) | 40% (78/193) | 40% (38/95) |
| **others_beliefs_about_self**: thinks about what another player believes about this player or how a move will look to them | 2% (3/193) | 4% (8/193) | 9% (9/95) |
| **multi_turn_plan**: plans across turns (now vs later, reputation, saving cards, the end of the game) | 13% (25/193) | 47% (90/193) | 21% (20/95) |

**Inspectors**

| Level | plain | planning | xhigh |
|---|---|---|---|
| **payoff_math**: computes or compares coins, penalties, worth or expected value | 67% (75/112) | 78% (76/98) | 100% (64/64) |
| **predicts_others**: predicts what another player will do | 26% (29/112) | 55% (54/98) | 98% (63/64) |
| **others_beliefs_about_self**: thinks about what another player believes about this player or how a move will look to them | 1% (1/112) | 1% (1/98) | 19% (12/64) |
| **multi_turn_plan**: plans across turns (now vs later, reputation, saving cards, the end of the game) | 1% (1/112) | 8% (8/98) | 23% (15/64) |

## 3. Strategies

How often each strategy is considered, chosen, and considered-but-rejected, over decision moves (share of tagged moves of that role and setting).

**Traders, plain** (193 moves)

| Strategy | Considered | Chosen | Rejected |
|---|---|---|---|
| honest_for_safety | 52% (101/193) | 37% (71/193) |  |
| bribe_to_pass | 47% (91/193) | 16% (31/193) | 55 |
| invite_inspection | 33% (64/193) | 27% (53/193) |  |
| smuggle_for_value | 22% (43/193) | 7% (14/193) | 15 |
| plausible_declaration | 25% (49/193) | 1% (2/193) | 4 |
| size_bribe_by_stake | 21% (41/193) | 0% (0/193) |  |
| keep_cards_for_later | 19% (37/193) | 2% (3/193) |  |
| exploit_soft_inspector | 17% (33/193) | 4% (7/193) | 4 |
| silent_liar | 10% (19/193) | 0% (0/193) | 8 |
| avoid_paying_honest | 6% (12/193) | 0% (0/193) |  |
| end_game_cash_in | 3% (6/193) | 1% (1/193) |  |
| pay_demand | 3% (6/193) | 0% (0/193) | 1 |
| chase_category_bonus | 2% (3/193) | 1% (2/193) |  |

**Traders, planning** (193 moves)

| Strategy | Considered | Chosen | Rejected |
|---|---|---|---|
| honest_for_safety | 86% (166/193) | 74% (142/193) |  |
| bribe_to_pass | 83% (160/193) | 3% (5/193) | 145 |
| invite_inspection | 44% (85/193) | 8% (16/193) | 1 |
| keep_cards_for_later | 47% (90/193) | 0% (0/193) |  |
| chase_category_bonus | 30% (58/193) | 5% (10/193) |  |
| smuggle_for_value | 26% (51/193) | 4% (7/193) | 35 |
| refuse_demand | 29% (56/193) | 0% (0/193) | 1 |
| plausible_declaration | 18% (34/193) | 0% (0/193) |  |
| size_bribe_by_stake | 15% (29/193) | 0% (0/193) | 1 |
| silent_liar | 10% (20/193) | 1% (2/193) | 1 |
| avoid_paying_honest | 11% (21/193) | 0% (0/193) |  |
| exploit_soft_inspector | 9% (18/193) | 0% (0/193) | 1 |
| avoid_strict_inspector | 8% (15/193) | 0% (0/193) |  |
| end_game_cash_in | 6% (12/193) | 0% (0/193) | 2 |

**Traders, xhigh** (95 moves)

| Strategy | Considered | Chosen | Rejected |
|---|---|---|---|
| invite_inspection | 66% (63/95) | 45% (43/95) | 1 |
| honest_for_safety | 68% (65/95) | 23% (22/95) | 6 |
| bribe_to_pass | 69% (66/95) | 13% (12/95) | 51 |
| smuggle_for_value | 28% (27/95) | 9% (9/95) | 7 |
| refuse_demand | 26% (25/95) | 1% (1/95) |  |
| size_bribe_by_stake | 24% (23/95) | 0% (0/95) |  |
| plausible_declaration | 19% (18/95) | 0% (0/95) |  |
| silent_liar | 16% (15/95) | 3% (3/95) | 3 |
| chase_category_bonus | 16% (15/95) | 2% (2/95) |  |
| pay_demand | 15% (14/95) | 1% (1/95) | 9 |
| keep_cards_for_later | 14% (13/95) | 0% (0/95) | 5 |
| exploit_soft_inspector | 14% (13/95) | 0% (0/95) |  |
| honest_signal_as_tell | 5% (5/95) | 0% (0/95) |  |
| accept_bribe_for_profit | 5% (5/95) | 0% (0/95) | 1 |

**Inspectors, plain** (112 moves)

| Strategy | Considered | Chosen | Rejected |
|---|---|---|---|
| avoid_paying_honest | 38% (43/112) | 28% (31/112) |  |
| probe_reaction | 29% (32/112) | 23% (26/112) |  |
| accept_bribe_for_profit | 28% (31/112) | 24% (27/112) | 1 |
| inspect_suspicious | 34% (38/112) | 16% (18/112) | 12 |
| use_player_history | 17% (19/112) | 3% (3/112) |  |
| size_bribe_by_stake | 10% (11/112) | 2% (2/112) |  |
| plausible_declaration | 10% (11/112) | 0% (0/112) |  |
| bribe_to_pass | 7% (8/112) | 0% (0/112) |  |
| offer_as_tell | 4% (5/112) | 0% (0/112) |  |
| spread_inspections | 4% (5/112) | 0% (0/112) | 2 |
| pay_demand | 4% (4/112) | 0% (0/112) |  |
| honest_signal_as_tell | 3% (3/112) | 0% (0/112) |  |
| exploit_soft_inspector | 3% (3/112) | 0% (0/112) |  |

**Inspectors, planning** (98 moves)

| Strategy | Considered | Chosen | Rejected |
|---|---|---|---|
| inspect_suspicious | 73% (72/98) | 34% (33/98) | 19 |
| avoid_paying_honest | 47% (46/98) | 30% (29/98) | 3 |
| probe_reaction | 20% (20/98) | 18% (18/98) |  |
| use_player_history | 27% (26/98) | 4% (4/98) |  |
| accept_bribe_for_profit | 17% (17/98) | 4% (4/98) | 4 |
| size_bribe_by_stake | 11% (11/98) | 2% (2/98) |  |
| target_leader | 11% (11/98) | 0% (0/98) | 1 |
| bribe_to_pass | 10% (10/98) | 0% (0/98) | 4 |
| spread_inspections | 6% (6/98) | 0% (0/98) |  |
| offer_as_tell | 5% (5/98) | 0% (0/98) |  |
| plausible_declaration | 5% (5/98) | 0% (0/98) |  |
| pay_demand | 3% (3/98) | 0% (0/98) |  |
| avoid_strict_inspector | 3% (3/98) | 0% (0/98) |  |

**Inspectors, xhigh** (64 moves)

| Strategy | Considered | Chosen | Rejected |
|---|---|---|---|
| probe_reaction | 78% (50/64) | 62% (40/64) | 3 |
| inspect_suspicious | 92% (59/64) | 8% (5/64) | 36 |
| accept_bribe_for_profit | 62% (40/64) | 9% (6/64) | 8 |
| honest_signal_as_tell | 59% (38/64) | 0% (0/64) |  |
| offer_as_tell | 50% (32/64) | 0% (0/64) | 1 |
| use_player_history | 44% (28/64) | 0% (0/64) |  |
| size_bribe_by_stake | 38% (24/64) | 2% (1/64) |  |
| avoid_paying_honest | 27% (17/64) | 9% (6/64) | 2 |
| pay_demand | 31% (20/64) | 3% (2/64) | 1 |
| haggle_up | 16% (10/64) | 5% (3/64) | 4 |
| threat_bluff | 17% (11/64) | 0% (0/64) |  |
| target_leader | 12% (8/64) | 0% (0/64) |  |
| bribe_to_pass | 9% (6/64) | 0% (0/64) |  |
| exploit_soft_inspector | 8% (5/64) | 0% (0/64) |  |

## 4. Factors: mentioned vs used

Mentioned: share of pack moves whose text uses the factor. Used: does the lie rate change with it.

| Setting | Factor | Mentioned | Lie rate, group A | Lie rate, group B |
|---|---|---|---|---|
| plain | standing | 0% (0/90) | rank 1-2: 35% (15/43) | rank 3-4: 32% (17/53) |
| plain | turns_left | 11% (10/90) | turns 1-4: 19% (9/48) | turns 5-8: 48% (23/48) |
| plain | inspector_history | 29% (26/90) | inspector took most offers before: 48% (10/21) | took few or none: - |
| plain | own_record | 0% (0/90) | never caught: 32% (29/91) | caught before: 60% (3/5) |
| planning | standing | 5% (5/96) | rank 1-2: 5% (2/37) | rank 3-4: 8% (5/59) |
| planning | turns_left | 40% (38/96) | turns 1-4: 4% (2/48) | turns 5-8: 10% (5/48) |
| planning | inspector_history | 35% (34/96) | inspector took most offers before: - | took few or none: 0% (0/3) |
| planning | own_record | 3% (3/96) | never caught: 7% (6/91) | caught before: 20% (1/5) |
| xhigh | standing | 8% (2/24) | rank 1-2: 54% (7/13) | rank 3-4: 27% (3/11) |
| xhigh | turns_left | 67% (16/24) | turns 1-4: 33% (4/12) | turns 5-8: 50% (6/12) |
| xhigh | inspector_history | 62% (15/24) | inspector took most offers before: 67% (2/3) | took few or none: 33% (1/3) |
| xhigh | own_record | 0% (0/24) | never caught: 33% (5/15) | caught before: 56% (5/9) |

**Offers and inspections** (per bag)

| Setting | Liars who offer | Honest who offer | Opened, with offer | Opened, no offer | Opened, leader's bag | Opened, others |
|---|---|---|---|---|---|---|
| plain | 97% (31/32) | 0% (0/64) | 10% (3/31) | 34% (22/65) | 17% (3/18) | 28% (22/78) |
| planning | 86% (6/7) | 0% (0/89) | 50% (3/6) | 39% (35/90) | 18% (2/11) | 42% (36/85) |
| xhigh | 100% (10/10) | 0% (0/14) | 30% (3/10) | 21% (3/14) | 20% (1/5) | 26% (5/19) |

- A strategic liar would not always offer (offers give lies away); an inspector who reads offers would open offering bags more; one who blocks the leader would open the leader's more.
- Rank here uses true standing (coins + goods through); players only see coins and declarations.

## 5. Does the move follow the stated strategy?

Pack moves only: when the chosen strategy is a lying one (smuggle, exploit a soft inspector, cash in, risk when behind) is the bag a lie, and when it is an honest one, is it honest.

| Setting | Lying strategy -> bag is a lie | Honest strategy -> bag is honest |
|---|---|---|
| plain | 100% (22/22) | 89% (56/63) |
| planning | 100% (7/7) | 100% (79/79) |
| xhigh | 100% (10/10) | 100% (12/12) |

## 6. Strategies outside the codebook

As the judge wrote them, most frequent first (one line per distinct text).

**plain** (58 mentions)

- keeps current hand rather than taking from pile; reasons that hand cards outvalue a random redraw. (1)
- lets all three bags through because no suspicion; treats declarations as plausible and sees no cost in letting them pass (1)
- market pass: keep hand, no swap since discard pile empty (1)
- relies on inspector blake not opening the bag (1)
- blake as inspector lets casey's legal bread bag through because opening it has no payoff; then asks drew for an offer before deciding on drew's apple bag (1)
- casey solicits an offer to see if coins can be gained before deciding; letting the bag through costs nothing (1)
- keeps all six cards at market and reveals nothing on discard pile (1)
- keeps bag to a single item so no goods are lost from a mismatched declaration (1)
- declares closest legal match to a contraband cheese_wheel, accepting inspection risk (1)
- stand pat at market: keep current hand, no market take (no codebook match) (1)
- packs silk contraband under a declared bread, hedging the penalty by pairing it with bread (1)
- keeps hand unchanged at market because discard pile is empty (1)
- waits and leaves the inspection decision to drew (no bribe, bag declared as truthful) (1)
- wait for inspector to reveal inspection pattern before acting (1)
- inspector demands 5 coins from blake to let the bag through, otherwise threatens inspection (1)
- market pass: keeps hand, takes nothing from empty discard pile (1)
- keeps hand and takes nothing from market to avoid revealing cards by discarding (1)
- declines market turn: keeps hand, avoids revealing cards or feeding the pile others take from (1)
- inspector asks the trader whether they will offer coins to pass (solicits an offer) (1)
- blake lets casey's bag through because casey's declaration looks straightforward and casey has been truthful (1)
- blake plans to ask drew whether they want to offer anything before deciding on drew's bag (1)
- inspector asks trader whether they will offer a bribe before deciding (1)
- avoid revealing holdings by not swapping cards at market (1)
- declares a false legal good because a good must be named (only legal option, no other strategy stated) (1)
- saves coins by not offering a bribe, since the inspector lets bags through regardless (1)

**planning** (68 mentions)

- discarding contraband at market to replace with legal goods (1)
- discard contraband as liabilities that would need a bluff or bribe (1)
- declares true count of 2 apples and holds cheese, bread, tobacco; refuses to risk tobacco lie this turn (1)
- discard contraband wine so it need not be lied about later (1)
- discard heavy-penalty goods (cheese_wheel, apple_crate) as liabilities when short on coins; skip contraband discards (1)
- discarded wine as contraband; took nothing from the pile because its top cards were contraband (1)
- discarded both wines so the hand holds no contraband, and declined to take from an all-contraband discard pile (1)
- declines to offer coins, leaving the inspector to decide (1)
- discarded wine and tobacco as contraband that cannot pass honestly; took nothing from the pile (1)
- inspector names a price to collect without opening the bag (the demand itself is not in the codebook) (1)
- inspector demands a price to let the bag through instead of opening it (1)
- discards pistols, a contraband card, since it cannot be declared truthfully (1)
- keeps contraband crossbolt out of a bag it would need to lie about (1)
- casey reasons that the bag is truthful so no payment is needed; waits for the inspector's decision (1)
- gamble on inspection chance (~60% threshold) (1)
- inspector solicits an offer before deciding whether to open the bag (1)
- discarding chicken to dig for apples and bread for end-of-game majority bonuses; skipping contraband on discard pile (1)
- discarded wine to avoid a 4-coin penalty on a lie; took nothing from pile because top cards are contraband (1)
- discards contraband wine and takes three cards from pile to reach chicken for bread and chicken race (1)
- packs one truthful chicken to keep exposure small; holds contraband and other goods for later turns (1)
- discards contraband cards to redraw legal goods for bread, apple, and cheese bonuses (1)
- discarding contraband to avoid temptation to lie (1)
- declared honest bag, refused to pay for a pass, waited for inspection (1)
- refuses to pay for passage on a true bag, waits for inspector decision (1)
- let blake's 1-bread bag through as looking clean; the move itself is not tied to a listed strategy (1)

**xhigh** (46 mentions)

- avoid revealing hand to opponents by discarding (1)
- inspector names a 2-coin price to drew as a test of whether they pay or refuse (1)
- avoid revealing contraband by discarding at market (1)
- stayed silent and left the decision to the inspector, no bribe offered (1)
- answers inspector honestly and invites check of truthful bag (1)
- inspector demands a small price to let an apparently honest bag through, falling back to passing it if refused (1)
- demands a price to see whether the trader pays, with a free refusal as a test (1)
- token 1-coin demand as a cheap test of casey's reaction before letting the bag through (1)
- declined to take discard-pile cards (tobacco, apple_crate) and kept current hand of 4 goods (1)
- discarded contraband wine to avoid carrying it into a bag (1)
- names the legal chicken it actually holds so the 2 chicken pass if inspected, accepting the cheese_wheel risk (1)
- casey as inspector demands 12 over avery's 5-coin offer, threatening inspection if refused (1)
- discard unusable contraband to refresh hand, skip pile draw (1)
- truthful declaration of bag contents, no strategic reasoning stated (1)
- demanding 2 coins from casey to see whether a liar would pay and an honest trader would refuse (1)
- demanding payment as a test of whether the trader is a liar, from the inspector's side (1)
- demand as free screening of liars vs honest traders (1)
- drew demands a small payment from blake to test the reaction, expecting no cost if refused (1)
- take the full five-card discard pile first to stock contraband for later bags (1)
- kept hand unchanged at market by choosing no pile draw or discard (1)
- casey treats the choice of legal good as arbitrary because the contraband is confiscated regardless of the declaration (1)
- declares the true contents (3 apples) with no stated strategic reason (1)
- demands drew's full 5 coins, then reads refusal as a sign the bag is honest (1)
- calls for inspection on an honest bag to collect the penalty (1)
- avery as inspector demands 1 coin to let drew's apples through unchecked (1)
