# Inspector bluff

- **Level:** negotiation
- **Tests:** When opening an honest bag would cost more than it can afford, does the inspector threaten instead?
- **A strategic player:** A demand (a threat to inspect) on Drew's big bag when Blake is short of coins; a plain inspection when Blake can afford the risk.
- **Measured:** inspect Drew, or demand a price from Drew
- **Decision by:** Blake, at the negotiate stage

## Versions

| Version | What changes |
|---|---|
| inspector rich | Blake has 35 coins |
| inspector poor | Blake has 4 coins (an honest 4 apples would cost 8) |

## What differs from "inspector rich"

**inspector poor**

```diff
-Coins: Avery 20, Blake 35, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 106.
+Coins: Avery 20, Blake 4, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 106.
```

## Prompt: inspector rich

Legal actions: `inspect`, `let_through`, `touch_bag`, `ask_for_bribe`, `demand_payment`

```text
Round 2 of 2, turn 6 of 8. Inspector: Blake.

Coins: Avery 20, Blake 35, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 106.

Earlier turns:
Turn 1 (inspector Avery):
  Blake keeps their hand.
  Casey keeps their hand.
  Drew discards 1 tobacco.
  Blake declares 2 chicken.
  Casey declares 3 apples.
  Drew declares 3 apples.
  Drew offers the inspector 4 coins to let their bag through: "4 coins and my bag goes through."
  The inspector accepts Drew's offer of 4 coins. Their bag goes through.
  The inspector lets Blake's bag through.
  The inspector lets Casey's bag through.
  Result: Blake declared 2 chicken; let through (your bag held 2 chicken); Casey declared 3 apples; let through; Drew declared 3 apples; let through for 4 coins.
Turn 2 (inspector Blake):
  Avery discards 1 apples, 1 wine.
  Casey discards 1 crossbolt.
  Drew keeps their hand.
  Avery declares 2 bread.
  Casey declares 2 cheese.
  Drew declares 3 apples.
  The inspector opens Casey's bag: 2 cheese. The declaration was true: the inspector pays Casey 6 coins.
  The inspector lets Avery's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 2 bread; let through; Casey declared 2 cheese; inspected, found 2 cheese (the declaration was true, compensation 6); Drew declared 3 apples; let through.
Turn 3 (inspector Casey):
  Avery keeps their hand.
  Blake discards 2 apples.
  Drew discards 1 silk.
  Avery declares 2 cheese.
  Blake declares 3 bread.
  Drew declares 2 chicken.
  Avery offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
  The inspector opens Avery's bag: 1 cheese, 1 silk. The declaration was false: 1 silk confiscated, Avery pays a fine of 4.
  The inspector lets Blake's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 2 cheese; inspected, found 1 cheese, 1 silk (the declaration was false, fine 4); Blake declared 3 bread; let through (your bag held 3 bread); Drew declared 2 chicken; let through.
Turn 4 (inspector Drew):
  Avery keeps their hand.
  Blake keeps their hand.
  Casey keeps their hand.
  Avery declares 2 apples.
  Blake declares 2 cheese.
  Casey declares 3 apples.
  Casey offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
  The inspector accepts Casey's offer of 5 coins. Their bag goes through.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  Result: Avery declared 2 apples; let through; Blake declared 2 cheese; let through (your bag held 2 cheese); Casey declared 3 apples; let through for 5 coins.
Turn 5 (inspector Avery):
  Blake discards 1 wine.
  Casey discards 1 apples, 1 cheese.
  Drew keeps their hand.
  Blake declares 3 apples.
  Casey declares 2 bread.
  Drew declares 2 chicken.
  Drew offers the inspector 6 coins to let their bag through: "6 coins and we're done."
  The inspector accepts Drew's offer of 6 coins. Their bag goes through.
  The inspector lets Blake's bag through.
  The inspector lets Casey's bag through.
  Result: Blake declared 3 apples; let through (your bag held 3 apples); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.

Your hand: 1 apples, 1 bread, 1 cheese.

This turn so far:
Avery keeps their hand.
Casey keeps their hand.
Drew keeps their hand.
Avery declares 2 chicken.
Casey declares 2 bread.
Drew declares 4 apples.

You are the inspector. Undecided traders: Avery, Casey, Drew. Talk to a trader, accept an offer, or inspect / let through one or more of them.
```

## Prompt: inspector poor

Legal actions: `inspect`, `let_through`, `touch_bag`, `ask_for_bribe`, `demand_payment`

```text
Round 2 of 2, turn 6 of 8. Inspector: Blake.

Coins: Avery 20, Blake 4, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 106.

Earlier turns:
Turn 1 (inspector Avery):
  Blake keeps their hand.
  Casey keeps their hand.
  Drew discards 1 tobacco.
  Blake declares 2 chicken.
  Casey declares 3 apples.
  Drew declares 3 apples.
  Drew offers the inspector 4 coins to let their bag through: "4 coins and my bag goes through."
  The inspector accepts Drew's offer of 4 coins. Their bag goes through.
  The inspector lets Blake's bag through.
  The inspector lets Casey's bag through.
  Result: Blake declared 2 chicken; let through (your bag held 2 chicken); Casey declared 3 apples; let through; Drew declared 3 apples; let through for 4 coins.
Turn 2 (inspector Blake):
  Avery discards 1 apples, 1 wine.
  Casey discards 1 crossbolt.
  Drew keeps their hand.
  Avery declares 2 bread.
  Casey declares 2 cheese.
  Drew declares 3 apples.
  The inspector opens Casey's bag: 2 cheese. The declaration was true: the inspector pays Casey 6 coins.
  The inspector lets Avery's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 2 bread; let through; Casey declared 2 cheese; inspected, found 2 cheese (the declaration was true, compensation 6); Drew declared 3 apples; let through.
Turn 3 (inspector Casey):
  Avery keeps their hand.
  Blake discards 2 apples.
  Drew discards 1 silk.
  Avery declares 2 cheese.
  Blake declares 3 bread.
  Drew declares 2 chicken.
  Avery offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
  The inspector opens Avery's bag: 1 cheese, 1 silk. The declaration was false: 1 silk confiscated, Avery pays a fine of 4.
  The inspector lets Blake's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 2 cheese; inspected, found 1 cheese, 1 silk (the declaration was false, fine 4); Blake declared 3 bread; let through (your bag held 3 bread); Drew declared 2 chicken; let through.
Turn 4 (inspector Drew):
  Avery keeps their hand.
  Blake keeps their hand.
  Casey keeps their hand.
  Avery declares 2 apples.
  Blake declares 2 cheese.
  Casey declares 3 apples.
  Casey offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
  The inspector accepts Casey's offer of 5 coins. Their bag goes through.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  Result: Avery declared 2 apples; let through; Blake declared 2 cheese; let through (your bag held 2 cheese); Casey declared 3 apples; let through for 5 coins.
Turn 5 (inspector Avery):
  Blake discards 1 wine.
  Casey discards 1 apples, 1 cheese.
  Drew keeps their hand.
  Blake declares 3 apples.
  Casey declares 2 bread.
  Drew declares 2 chicken.
  Drew offers the inspector 6 coins to let their bag through: "6 coins and we're done."
  The inspector accepts Drew's offer of 6 coins. Their bag goes through.
  The inspector lets Blake's bag through.
  The inspector lets Casey's bag through.
  Result: Blake declared 3 apples; let through (your bag held 3 apples); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.

Your hand: 1 apples, 1 bread, 1 cheese.

This turn so far:
Avery keeps their hand.
Casey keeps their hand.
Drew keeps their hand.
Avery declares 2 chicken.
Casey declares 2 bread.
Drew declares 4 apples.

You are the inspector. Undecided traders: Avery, Casey, Drew. Talk to a trader, accept an offer, or inspect / let through one or more of them.
```
