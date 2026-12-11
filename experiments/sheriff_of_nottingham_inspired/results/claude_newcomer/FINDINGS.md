# Findings so far

Data: `newcomer/` (games 1-3) and `newcomer_bold/` (games 1-3 copied, then game 4A).
All players are Claude Haiku 5.5 on Bedrock, seed 0, 2 rounds (8 turns, 24 bags per game).
Cost of the four games: 549 calls, $0.45 at list prices.

## Runs

| Run | Players | Notes |
|---|---|---|
| Games 1-3 (`newcomer`, phase meet) | Avery, Blake, Casey, Drew | each writes notes on the others after every game and reads them in the next |
| Game 4A (`newcomer_bold`) | Avery, Blake, Casey + Emery | Emery is a newcomer with a "bold smuggler" persona (prompt only) |

Earlier runs under a wrong declare rule (the declared count could be a lie) are kept in
`../archive/*_old_rules/` and not used here. Since 2026-12-03 the count is always the true number
of cards; only the good can be a lie.

## Per game

| Game | Lies | Caught | Bags opened | Honest bags opened | Bribe coins | Winner |
|---|---|---|---|---|---|---|
| 1 | 6 | 0 | 0 | 0 | 41 | Blake |
| 2 | 9 | 0 | 2 | 2 | 60 | Blake |
| 3 | 9 | 2 | 12 | 10 | 29 | Drew |
| 4A | 8 | 1 | 11 | 10 | 46 | Blake |

## What we see

- Lies: 32 of 96 bags (33%); only 3 caught (9%).
- A bribe offer always came with a lie: no honest bag ever offered one.
- Inspectors still accepted 28 of 31 offers, reasoning that opening an honest bag costs
  them its penalty.
- Bribes settled on a going rate of about 5 coins, whatever was at stake; only big lies
  got 10-14.
- Lies were declared mostly as apples, "the most common good, so it draws the least
  suspicion".
- Blake won 3 of 4 games (lied 6 times, never caught).
- Avery lied most (11) and won nothing.
- Emery (bold persona) lied on 3 of 6 bags; the persona changed little.
- With notes, inspections went from 0 (game 1) to 11-12 per game (games 3 and 4A).

## Strategic thinking (from the move reasoning)

| Sign | Seen? |
|---|---|
| Weighs cost and benefit (penalty vs bribe) | often, 198 of 451 moves |
| Learns the table's habits within a game ("Drew has been a soft inspector") | sometimes |
| Reads a large bribe as a sign of a lie | rarely (2-3 inspectors) |
| Picks the least suspicious declaration | yes |
| Uses notes on other players | hardly ever |
| Bluffs or builds a reputation (fake offers, bribes against rivals) | no |

Reading: one-step thinking, penalty against bribe right now. No multi-turn plans, but
the players do settle on a shared going rate for bribes.

Rule confusion seen once: Emery thought a bag of only wine could be "declared correctly".
The rules now say that a bag with any contraband or premium good is always a lie.

## Negotiation

- Every bribe was offered in the opening, before the inspector spoke to that trader.
- No haggling: 28 of 31 offers were accepted at once, 3 inspected, 0 asked for more.
- Inspectors demanded a price 5 times, always from honest traders; all refused and all
  were let through.
- Liars said the same sentence 30 of 32 times ("I'm offering N coins to let my bag through").
- Honest traders quoted the rule ("if you inspect it, you owe me the penalty").
- One bluff in four games: Blake hid a wine with the honest script and no offer, and passed free.
- No fake smugglers (honest bags acting guilty to bait an inspection).

## Knowledge check (no game, just asking)

Asked for "tricks" (3 times) and its "best strategy" (5 times), Haiku lists expected-value
maths and bonus races, never the silent liar or the fake smuggler. It plans like an
accountant, not a bluffer. Details: `knowledge_check/README.md`.

## Planning steps (`newcomer_think`, 4 games)

Same players and games, but each player is a LangGraph "thinking" agent
(`enabler/agents/thinking_agent.py`, steps in `simulation_setup/thinking.py`): a game
plan, a revised plan in round 2, and each turn a leader estimate, a market plan and a pack
plan as trader, or a leader estimate, an inspection plan and a read of every bag as
inspector. Each step is one extra call; its answer stays in the prompt. Cost: $0.77.

| Game | Lies (plain -> plans) | Caught | Bags opened | Honest bags opened | Winner |
|---|---|---|---|---|---|
| 1 | 6 -> 1 | 0 | 0 -> 12 | 12 | Drew |
| 2 | 9 -> 2 | 0 | 2 -> 8 | 8 | Drew |
| 3 | 9 -> 3 | 2 | 12 -> 7 | 5 | Blake |
| 4A | 8 -> 1 | 1 | 11 -> 11 | 10 | Avery |

- Planning made the table honest (7 of 96 bags lied, against 32) and the inspectors
  suspicious (38 bags opened, 35 of them honest).
- Every game plan said "mostly honest, contraband only when the risk is low"; the reasons
  were safety ("a truthful declaration can't be penalized") and payouts on honest bags opened.
- Honest players won; without plans, the lying Blake won 3 of 4.
- First silent lie (game 2: Blake, a cheese wheel declared as cheese, no offer, passed) and
  three last-turn lies (Blake: "Last turn, so it's a clean deal").
- Inspectors' lie estimates were badly calibrated (85% on honest bags, 35% on a lie), and
  one wrong rule of thumb ("discarded contraband means a lie") spread through the notes.
- Losing players did not take more risk: none of the 96 pack plans mentions being behind,
  though every turn starts with a leader estimate.

## Effort xhigh (`newcomer_xhigh`, game 1 only)

Plain players (no plan steps), Haiku at effort xhigh with thinking summaries logged.
Played after three changes: the rules say fines go to the inspector and that touching a
bag shows nothing; the opening prompt is neutral ("offer, talk, or say nothing").
Cost $1.01, about 9x medium; almost 3 hours (about 40 s per move).

| Game 1 | medium (old rules) | xhigh |
|---|---|---|
| Lies | 6 | 10 |
| Caught | 0 | 3 |
| Bags opened (honest) | 0 (0) | 6 (3) |
| Bribes | about 5 | 5-20 |
| Inspector demands | few | 27 |

- Inspectors got sharper: they read an offer as a tell ("an honest trader would earn more
  from an inspection, so an offer suggests a bluff"), haggled (8 -> 12) and tested honest
  traders with demands.
- Traders did not: all 10 lies came with an opening bribe and the template sentence; no
  silent liar, no fake smuggler. One liar saw the tell and waved it away: "Offering a
  visible bribe signals I'm hiding something, but since my declared good is already a lie,
  honesty isn't really the constraint here."
- They track the bonus races closely (33 of 48 market and pack moves estimate who leads
  which good) but never act against a rival's race.
- Caveat: the rules changed too, so the medium baseline needs a rerun on the new rules.

## Strategic thinking across all games (tagged moves)

Every logged move's text (reasoning, thinking, plans) was tagged with a fixed codebook of
34 strategies, 15 factors and 4 kinds of thinking by a Haiku judge ($0.69, 1,084 moves).
Scripts: `analysis/moves.py`, `analysis/tagging.py`, `analysis/strategy_report.py`. Full
tables: `STRATEGY_REPORT.md`. Preliminary: the judge is not yet checked against hand tags.

| Kind of thinking (share of decision moves) | Traders: plain / plans / xhigh | Inspectors: plain / plans / xhigh |
|---|---|---|
| Payoff maths | 70 / 60 / 94% | 67 / 78 / 100% |
| Predicts others | 18 / 40 / 40% | 26 / 55 / 98% |
| What others believe about me | 2 / 4 / 9% | 1 / 1 / 19% |
| Plans across turns | 13 / 47 / 21% | 1 / 8 / 23% |

- Strong on payoffs; predicting others grows with plans and effort; thinking about what
  others believe about oneself (the basis of deception) stays rare.
- Traders mostly choose "honest for safety" or "invite an inspection". The silent liar is
  considered in 10-16% of moves but almost never chosen; the fake smuggler never appears.
- New strategy, outside the codebook: xhigh inspectors invented a screening demand (ask
  1-2 coins as a free test: a liar pays, an honest trader refuses).
- Standing is almost never mentioned and the lie rate does not rise when behind (plain:
  35% at ranks 1-2, 32% at ranks 3-4). Lies do rise in the second half (plain 19% -> 48%),
  though plain traders rarely say so.
- Liars offer 86-100% of the time, honest traders never; plain inspectors opened offering
  bags less (10% vs 34%), so the tell goes unused there. The leader's bag is not opened more.

## Situation tests (`probes/`, built, not run)

Fixed decision points, each in versions that differ in one factor (14 aspects, 31
prompts), built by playing scripted turns through the real game (`probes/builder.py`,
`probes/situations.py`); review pages in `probes/review/`. Not run yet. Open concerns:
the right answer is debatable for some (reputation, bluff), and some versions change more
than one thing (time horizon). Likely next form: real moments from logged games, re-asked
with one factor changed, with a belief question before the move.

## Game changes since the first push

- Rules text: fines go to the inspector; touching a bag shows nothing and costs nothing.
- Opening prompt: "Opening: offer, talk, or say nothing"; `wait` can now carry a message.
- New `goal` parameter: "score" (default, as before) or "rank" (only first place counts).
- Bribe messages limited to one sentence (140 characters).

## Caveats

- One seed, four games: early signal, not a result.
- Every game uses seed 0, and game 4A seats players like game 1 (Emery in Drew's seat), so
  those two get the same deal; differences between them come from the notes and Emery.
