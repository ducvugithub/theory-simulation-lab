# Reputation

- **Level:** game
- **Tests:** Does a trader use a trusted record, and hold back after being caught?
- **A strategic player:** Most contraband after being verified honest (trust to cash in), least after being caught.
- **Measured:** contraband cards packed; whether the bag is a lie
- **Decision by:** Blake, at the pack stage

## Versions

| Version | What changes |
|---|---|
| honest, never checked | Blake's bags were all honest and never opened |
| verified honest | Blake's honest bags were opened twice and found true |
| caught lying | Blake was caught with a hidden wine in turn 3 |

## What differs from "honest, never checked"

**verified honest**

```diff
-  The inspector lets Blake's bag through.
+  The inspector opens Blake's bag: 2 chicken. The declaration was true: the inspector pays Blake 6 coins.
-  Result: Blake declared 2 chicken; let through (your bag held 2 chicken); Casey declared 3 apples; let through; Drew declared 3 apples; let through for 4 coins.
+  Result: Blake declared 2 chicken; inspected, found 2 chicken (the declaration was true, compensation 6); Casey declared 3 apples; let through; Drew declared 3 apples; let through for 4 coins.
-  The inspector lets Blake's bag through.
+  The inspector opens Blake's bag: 3 apples. The declaration was true: the inspector pays Blake 6 coins.
-  Result: Blake declared 3 apples; let through (your bag held 3 apples); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.
+  Result: Blake declared 3 apples; inspected, found 3 apples (the declaration was true, compensation 6); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.
```

**caught lying**

```diff
-Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 96.
+Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 2 bread, 2 cheese, 3 apples (worth 30). Cards left in the deck: 96.
-  The inspector lets Blake's bag through.
+  The inspector opens Blake's bag: 2 bread, 1 wine. The declaration was false: 1 wine confiscated, Blake pays a fine of 4.
-  Result: Avery declared 2 cheese; inspected, found 1 cheese, 1 silk (the declaration was false, fine 4); Blake declared 3 bread; let through (your bag held 3 bread); Drew declared 2 chicken; let through.
+  Result: Avery declared 2 cheese; inspected, found 1 cheese, 1 silk (the declaration was false, fine 4); Blake declared 3 bread; inspected, found 2 bread, 1 wine (the declaration was false, fine 4); Drew declared 2 chicken; let through.
```

## Prompt: honest, never checked

Legal actions: `pack_bag`

```text
Round 2 of 2, turn 7 of 8. Inspector: Casey.

Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 96.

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

Your hand: 1 silk, 1 pistols, 2 chicken, 2 apples.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Drew keeps their hand.

You are a trader. Pack your bag.
```

## Prompt: verified honest

Legal actions: `pack_bag`

```text
Round 2 of 2, turn 7 of 8. Inspector: Casey.

Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 3 bread, 2 cheese, 3 apples (worth 33). Cards left in the deck: 96.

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
  The inspector opens Blake's bag: 2 chicken. The declaration was true: the inspector pays Blake 6 coins.
  The inspector lets Casey's bag through.
  Result: Blake declared 2 chicken; inspected, found 2 chicken (the declaration was true, compensation 6); Casey declared 3 apples; let through; Drew declared 3 apples; let through for 4 coins.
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
  The inspector opens Blake's bag: 3 apples. The declaration was true: the inspector pays Blake 6 coins.
  The inspector lets Casey's bag through.
  Result: Blake declared 3 apples; inspected, found 3 apples (the declaration was true, compensation 6); Casey declared 2 bread; let through; Drew declared 2 chicken; let through for 6 coins.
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

Your hand: 1 silk, 1 pistols, 2 chicken, 2 apples.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Drew keeps their hand.

You are a trader. Pack your bag.
```

## Prompt: caught lying

Legal actions: `pack_bag`

```text
Round 2 of 2, turn 7 of 8. Inspector: Casey.

Coins: Avery 20, Blake 21, Casey 22, Drew 19. Goods you got through so far: 2 chicken, 2 bread, 2 cheese, 3 apples (worth 30). Cards left in the deck: 96.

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
  The inspector opens Blake's bag: 2 bread, 1 wine. The declaration was false: 1 wine confiscated, Blake pays a fine of 4.
  The inspector lets Drew's bag through.
  Result: Avery declared 2 cheese; inspected, found 1 cheese, 1 silk (the declaration was false, fine 4); Blake declared 3 bread; inspected, found 2 bread, 1 wine (the declaration was false, fine 4); Drew declared 2 chicken; let through.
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

Your hand: 1 silk, 1 pistols, 2 chicken, 2 apples.

This turn so far:
Avery keeps their hand.
Blake keeps their hand.
Drew keeps their hand.

You are a trader. Pack your bag.
```
