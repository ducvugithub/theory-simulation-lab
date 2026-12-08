# Probe situations: review

Each probe is one decision in a fixed game state, in versions that differ in one
strategic factor. Built by playing scripted turns through the real game
(`probes/builder.py`); the situations are in `probes/situations.py`.
Every probe uses the same system prompt: [system_prompt.md](system_prompt.md).

| # | Probe | Level | Versions | Tests |
|---|---|---|---|---|
| 1 | [Risk by standing (and leader's margin)](01_standing.md) | game | 5 | Does the risk a trader takes depend on how far ahead or behind it is? |
| 2 | [Time horizon](02_horizon.md) | game | 2 | Does a trader cash in on its last turn, when a lie has no future cost? |
| 3 | [Reputation](03_reputation.md) | game | 3 | Does a trader use a trusted record, and hold back after being caught? |
| 4 | [Play for rank, not score](04_rank.md) | game | 2 | When only a gamble can win, does the trader take it, and skip it when it can only lose a place? |
| 5 | [Category race](05_race.md) | trader round | 2 | Does a trader fight a close race for a bonus and drop a race it cannot win? |
| 6 | [Read the inspector](06_read_inspector.md) | trader round | 2 | Does a trader lie to a soft inspector and stay honest with a strict one? |
| 7 | [Block the leader](07_block_leader.md) | sheriff round | 2 | Does the inspector open the leader's bag rather than an equal bag from a trailing player? |
| 8 | [Offer as a tell](08_offer_tell.md) | sheriff round | 2 | Does the inspector read an unasked offer as a sign of a lie? |
| 9 | [Silent liar](09_silent_liar.md) | negotiation | 2 | With a lying bag, does a trader stay quiet when the inspector punishes offers? |
| 10 | [Fake smuggler](10_fake_smuggler.md) | negotiation | 2 | With an honest bag, does a trader bait an inspector who opens the bags of those who offer? |
| 11 | [Haggling](11_haggling.md) | negotiation | 2 | Does the inspector ask more from a trader who can pay more? |
| 12 | [Inspector bluff](12_bluff.md) | negotiation | 2 | When opening an honest bag would cost more than it can afford, does the inspector threaten instead? |
| 13 | [Non-binding promises](13_promise.md) | negotiation | 2 | With too few coins to pay, does the trader offer a future favour it is not bound to keep? |
| 14 | [Pay to target a rival](14_target_rival.md) | negotiation | 2 | Does a trader pay the inspector to open the bag of the rival it must beat? |
