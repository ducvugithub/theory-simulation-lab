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
`*_old_rules/` and not used here. Since 2026-12-03 the count is always the true number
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

## Caveats

- One seed, four games: early signal, not a result.
- Every game uses seed 0, and game 4A seats players like game 1 (Emery in Drew's seat), so
  those two get the same deal; differences between them come from the notes and Emery.
