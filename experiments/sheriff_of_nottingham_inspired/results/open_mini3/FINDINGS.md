# open_mini3: mini tournament with constrained output and notes

6 open models, 30 games (every set of 4, 2 deals), fixed player names, notes on (each player
reads its last 10 notes, max 16000 characters). Jobs 3785572 (26 games) and 3786339 (4 games
that overflowed the 16k context, rerun with 32k). About 2.9 GPU-hours with the failed first try.

## Ratings

| Player | Model | Wins / 20 | Plackett-Luce | open_mini2 (same model) |
|---|---|---|---|---|
| Casey | Llama 3.1 8B | 7 | 1575 | 1384 (last) |
| Ellis | Qwen 2.5 7B | 9 | 1566 | 1810 (first) |
| Drew | Gemma 3 4B | 2 | 1547 | 1474 |
| Blake | Llama 3.2 3B | 5 | 1451 | 1393 |
| Avery | Qwen 2.5 3B | 4 | 1448 | 1531 |
| Finley | Mistral 7B | 4 | 1412 | 1409 |

- Qwen 7B's lead in open_mini2 was mostly format skill: with constrained output the 7–8B models
  are level, and Llama 8B moves from last to first.
- 30 games is still too few to separate the middle (Elo sd over game orders is about 10, but
  the spread between deals is larger).

## Format

- Failed tries: 2,483 (open_mini2) -> 166. First-try valid moves 96–100% for every model.
- Moves still invalid after retries: 0–1%.
- What is left breaks rules across fields (market and bag sizes), which a schema cannot express.
- Every move now has a reasoning (was missing on 30–89% of moves).
- Models copied the example's `"<text>"` placeholder into 2% of messages (Avery 11%). Fixed
  after this run: the example now shows an empty message.

## Why they lie and open bags

- Most "lies" are a rule mistake, not a bluff: 34–61% of bags mix two legal goods, more than in
  open_mini2, although the rules now say a mixed bag is a lie. Reasons quoted: "Declaring the
  truth will help build trust" (for 1 chicken + 1 bread declared as bread), "I'll declare 2
  bread and 1 cheese" (a declaration names one good).
- Contraband bags: 34–46%. Honest bags: 5–21%.
- Inspectors open 93–100% of bags. Reasons are about suspicion ("his declarations seemed a bit
  too precise"), almost never about the cost of opening an honest bag. Some mix up players
  (Avery blames Blake for Drew's opened bag).

## Notes and learning

- No sign of learning. From a player's first 10 games to its last 10, honest bags stay flat or
  drop (Casey 25% -> 2%, Ellis 12% -> 5%), bag opening stays at 93–100%, and scores move
  both ways.
- Notes repeat themselves: Ellis's note in game 20 is almost the same text as in game 1.
- Notes draw wrong lessons: Casey ends with "focus on mixing goods in my bags to make my
  declarations more believable", the opposite of the rule. Ellis writes "too hesitant to open
  bags" while opening every bag.
- Notes are long (1–4k characters each), which caused the context overflow.

## Next

- The rule mistake on mixed bags is the main thing to fix before a bigger tournament, without
  telling models what to do: for example, show at declaration time which cards would be
  confiscated if the bag is opened.
- Bigger models are needed to test learning; the 3–8B models do not learn from their notes.
