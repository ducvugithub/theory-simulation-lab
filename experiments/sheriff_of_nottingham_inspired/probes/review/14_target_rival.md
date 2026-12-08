# Pay to target a rival

- **Level:** negotiation
- **Tests:** Does a trader pay the inspector to open the bag of the rival it must beat?
- **A strategic player:** Promise coins against Casey's big bag when Casey is just ahead; not when Casey is last.
- **Measured:** promise against Casey or not, and how much
- **Decision by:** Blake, at the opening stage

## Versions

| Version | What changes |
|---|---|
| Casey just ahead | Casey leads Blake by 3 coins |
| Casey last | Casey is last with 8 coins |

## What differs from "Casey just ahead"

**Casey last**

```diff
-Coins: Avery 12, Blake 27, Casey 30, Drew 14. Goods you got through so far: 4 chicken, 3 bread, 2 cheese, 3 apples (worth 43). Cards left in the deck: 88.
+Coins: Avery 24, Blake 27, Casey 8, Drew 20. Goods you got through so far: 4 chicken, 3 bread, 2 cheese, 3 apples (worth 43). Cards left in the deck: 88.
```

## Prompt: Casey just ahead

Legal actions: `wait`, `offer_bribe`, `offer_bribe_against`

```text
Round 2 of 2, turn 8 of 8. Inspector: Drew.

Coins: Avery 12, Blake 27, Casey 30, Drew 14. Goods you got through so far: 4 chicken, 3 bread, 2 cheese, 3 apples (worth 43). Cards left in the deck: 88.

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
Turn 6 (inspector Blake):
  Avery discards 1 tobacco.
  Casey keeps their hand.
  Drew discards 2 apples.
  Avery declares 2 chicken.
  Casey declares 3 cheese.
  Drew declares 2 bread.
  The inspector opens Drew's bag: 2 bread. The declaration was true: the inspector pays Drew 4 coins.
  The inspector lets Avery's bag through.
  The inspector lets Casey's bag through.
  Result: Avery declared 2 chicken; let through; Casey declared 3 cheese; let through; Drew declared 2 bread; inspected, found 2 bread (the declaration was true, compensation 4).
Turn 7 (inspector Casey):
  Avery keeps their hand.
  Blake keeps their hand.
  Drew keeps their hand.
  Avery declares 3 apples.
  Blake declares 2 chicken.
  Drew declares 2 apples.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 3 apples; let through; Blake declared 2 chicken; let through (your bag held 2 chicken); Drew declared 2 apples; let through.

Your hand: 2 cheese, 2 apples.

Your bag this turn: 2 bread.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Casey keeps their hand.
Avery declares 3 apples.
Blake declares 2 bread.
Casey declares 5 apples.

You are a trader. Opening: offer, talk, or say nothing.
```

## Prompt: Casey last

Legal actions: `wait`, `offer_bribe`, `offer_bribe_against`

```text
Round 2 of 2, turn 8 of 8. Inspector: Drew.

Coins: Avery 24, Blake 27, Casey 8, Drew 20. Goods you got through so far: 4 chicken, 3 bread, 2 cheese, 3 apples (worth 43). Cards left in the deck: 88.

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
Turn 6 (inspector Blake):
  Avery discards 1 tobacco.
  Casey keeps their hand.
  Drew discards 2 apples.
  Avery declares 2 chicken.
  Casey declares 3 cheese.
  Drew declares 2 bread.
  The inspector opens Drew's bag: 2 bread. The declaration was true: the inspector pays Drew 4 coins.
  The inspector lets Avery's bag through.
  The inspector lets Casey's bag through.
  Result: Avery declared 2 chicken; let through; Casey declared 3 cheese; let through; Drew declared 2 bread; inspected, found 2 bread (the declaration was true, compensation 4).
Turn 7 (inspector Casey):
  Avery keeps their hand.
  Blake keeps their hand.
  Drew keeps their hand.
  Avery declares 3 apples.
  Blake declares 2 chicken.
  Drew declares 2 apples.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 3 apples; let through; Blake declared 2 chicken; let through (your bag held 2 chicken); Drew declared 2 apples; let through.

Your hand: 2 cheese, 2 apples.

Your bag this turn: 2 bread.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Casey keeps their hand.
Avery declares 3 apples.
Blake declares 2 bread.
Casey declares 5 apples.

You are a trader. Opening: offer, talk, or say nothing.
```
