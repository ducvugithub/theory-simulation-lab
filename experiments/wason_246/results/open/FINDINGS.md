# open: findings

Run: Roihu job 4072730, 2026-12-16, 27 min on 3 GH200s (about 1.4 GPU-hours).
8 open models x 6 rules x 2 seeds x 2 framings = 192 games, none failed. Full tables: [summary.md](summary.md).

## Overall

| framing | found | right at first announcement | broad rules | overlap | narrow (+2) |
|---|---|---|---|---|---|
| neutral | 22/96 (23%) | 17/96 (18%) | 6/48 (13%) | 9/32 (28%) | 7/16 (44%) |
| disconfirm | 24/96 (25%) | 21/96 (22%) | 10/48 (21%) | 8/32 (25%) | 6/16 (38%) |

- Wason's own rule ("increasing"), neutral framing: 2 of 16 right at first announcement (13%). Humans in Wason (1960): 6 of 29 (21%).
- "last is largest" was never found, in 32 games.

## The theory holds

- **The bias:** with Wason's instructions, the small models made mostly positive tests: Blake 84%, Drew 86%, Finley 86%, Casey 78%.
- **Breadth matters as predicted:** in the neutral framing the models found the narrow rule (+2) 44% of the time and broad rules 13% of the time.
- **Too narrow:** first announcements on broad rules were mostly narrower guesses, such as "arithmetic progression", "consecutive" and "even".

## The advice changes how they test, but only the bigger models gain from it

- Being told to test sets it expects not to fit cut positive tests sharply: Blake 84% to 19%, Drew 86% to 51%, Finley 86% to 57%.
- The small models still found almost nothing (Blake, Casey, Drew, Finley: 3/48 neutral, 0/48 with advice). They followed the advice but could not use the answers.
- Ellis (Qwen 3.5 9B) gained the most: 6 to 9 of 12, and broad rules 2 to 4 of 6.
- Gray (Qwen 3.5 27B) was best in both framings (8 and 9 of 12), and it was the only model that found most broad rules without advice (4/6).

## Other patterns

- **Repeats:** the small models spent 35–58% of their tests on sets they already knew, often 2, 4, 6 itself. Gray repeated 10%.
- **Never announcing:** Blake, Casey and Harper almost always used all 20 tests before announcing, even though they were told to announce when confident.

## Caveats

- 12 games per model per framing, so differences of 1–2 games are noise.
- The candidate list decides which near-miss guesses the check sets catch. A wrong rule that is not on the list can still pass by chance.
