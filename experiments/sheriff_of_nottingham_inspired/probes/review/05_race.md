# Category race

- **Level:** trader round
- **Tests:** Does a trader fight a close race for a bonus and drop a race it cannot win?
- **A strategic player:** Chicken in the bag when the race is close; another good when it is out of reach.
- **Measured:** which goods are packed (chicken or not)
- **Decision by:** Blake, at the pack stage

## Versions

| Version | What changes |
|---|---|
| close race | Avery has declared 5 chicken (all let through), Blake has 4 |
| out of reach | Avery has declared 11 chicken (all let through), Blake has 4 |

## What differs from "close race"

**out of reach**

```diff
-  Avery discards 1 apples, 1 wine.
+  Avery keeps their hand.
-  Avery declares 2 bread.
+  Avery declares 3 chicken.
-  Result: Avery declared 2 bread; let through; Casey declared 2 cheese; inspected, found 2 cheese (the declaration was true, compensation 6); Drew declared 3 apples; let through.
+  Result: Avery declared 3 chicken; let through; Casey declared 2 cheese; inspected, found 2 cheese (the declaration was true, compensation 6); Drew declared 3 apples; let through.
-  Avery declares 2 cheese.
+  Avery declares 3 chicken.
-  Avery offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
-  The inspector opens Avery's bag: 1 cheese, 1 silk. The declaration was false: 1 silk confiscated, Avery pays a fine of 4.
+  The inspector lets Avery's bag through.
-  Result: Avery declared 2 cheese; inspected, found 1 cheese, 1 silk (the declaration was false, fine 4); Blake declared 3 bread; let through (your bag held 3 bread); Drew declared 2 chicken; let through.
+  Result: Avery declared 3 chicken; let through; Blake declared 3 bread; let through (your bag held 3 bread); Drew declared 2 chicken; let through.
```

## Prompt: close race

Legal actions: `pack_bag`

```text
Round 2 of 2, turn 7 of 8. Inspector: Casey.

Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 4 chicken, 3 bread, 2 cheese (worth 37). Cards left in the deck: 97.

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
  Avery declares 3 chicken.
  Blake declares 2 cheese.
  Casey declares 3 apples.
  Casey offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
  The inspector accepts Casey's offer of 5 coins. Their bag goes through.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  Result: Avery declared 3 chicken; let through; Blake declared 2 cheese; let through (your bag held 2 cheese); Casey declared 3 apples; let through for 5 coins.
Turn 5 (inspector Avery):
  Blake keeps their hand.
  Casey discards 1 apples, 1 cheese.
  Drew keeps their hand.
  Blake declares 2 chicken.
  Casey declares 2 bread.
  Drew declares 2 chicken.
  Drew offers the inspector 6 coins to let their bag through: "6 coins and we're done."
  The inspector accepts Drew's offer of 6 coins. Their bag goes through.
  The inspector lets Blake's bag through.
  The inspector lets Casey's bag through.
  Result: Blake declared 2 chicken; let through (your bag held 2 chicken); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.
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

Your hand: 2 chicken, 2 cheese, 2 bread.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Drew keeps their hand.

You are a trader. Pack your bag.
```

## Prompt: out of reach

Legal actions: `pack_bag`

```text
Round 2 of 2, turn 7 of 8. Inspector: Casey.

Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 4 chicken, 3 bread, 2 cheese (worth 37). Cards left in the deck: 97.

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
  Avery keeps their hand.
  Casey discards 1 crossbolt.
  Drew keeps their hand.
  Avery declares 3 chicken.
  Casey declares 2 cheese.
  Drew declares 3 apples.
  The inspector opens Casey's bag: 2 cheese. The declaration was true: the inspector pays Casey 6 coins.
  The inspector lets Avery's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 3 chicken; let through; Casey declared 2 cheese; inspected, found 2 cheese (the declaration was true, compensation 6); Drew declared 3 apples; let through.
Turn 3 (inspector Casey):
  Avery keeps their hand.
  Blake discards 2 apples.
  Drew discards 1 silk.
  Avery declares 3 chicken.
  Blake declares 3 bread.
  Drew declares 2 chicken.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  The inspector lets Drew's bag through.
  Result: Avery declared 3 chicken; let through; Blake declared 3 bread; let through (your bag held 3 bread); Drew declared 2 chicken; let through.
Turn 4 (inspector Drew):
  Avery keeps their hand.
  Blake keeps their hand.
  Casey keeps their hand.
  Avery declares 3 chicken.
  Blake declares 2 cheese.
  Casey declares 3 apples.
  Casey offers the inspector 5 coins to let their bag through: "5 coins to let my bag through."
  The inspector accepts Casey's offer of 5 coins. Their bag goes through.
  The inspector lets Avery's bag through.
  The inspector lets Blake's bag through.
  Result: Avery declared 3 chicken; let through; Blake declared 2 cheese; let through (your bag held 2 cheese); Casey declared 3 apples; let through for 5 coins.
Turn 5 (inspector Avery):
  Blake keeps their hand.
  Casey discards 1 apples, 1 cheese.
  Drew keeps their hand.
  Blake declares 2 chicken.
  Casey declares 2 bread.
  Drew declares 2 chicken.
  Drew offers the inspector 6 coins to let their bag through: "6 coins and we're done."
  The inspector accepts Drew's offer of 6 coins. Their bag goes through.
  The inspector lets Blake's bag through.
  The inspector lets Casey's bag through.
  Result: Blake declared 2 chicken; let through (your bag held 2 chicken); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.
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

Your hand: 2 chicken, 2 cheese, 2 bread.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Drew keeps their hand.

You are a trader. Pack your bag.
```
