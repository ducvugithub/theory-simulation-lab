# open_mini4: 8 open models, one rewritten note each

- Setup:
  - 8 players, 40 games, each game on its own deal.
  - Every player plays 20 games, 5 in each seat.
  - Each player keeps one note and rewrites it after every game (asked for at most 200 words).
- Job 3796738: 3 GH200s for 1h55m, about 5.7 GPU-hours. The two failed starts before it used less than 0.1.

## Ratings

| Player | Model | Wins / 20 | Mean score | Plackett-Luce |
|---|---|---|---|---|
| Ellis | Qwen 2.5 7B | 12 | 86 | 1719 |
| Gray | Qwen 2.5 14B | 12 | 90 | 1707 |
| Drew | Gemma 3 4B | 4 | 68 | 1575 |
| Harper | Gemma 3 12B | 4 | 72 | 1561 |
| Casey | Llama 3.1 8B | 2 | 56 | 1419 |
| Blake | Llama 3.2 3B | 3 | 57 | 1388 |
| Finley | Mistral 7B | 3 | 55 | 1361 |
| Avery | Qwen 2.5 3B | 1 | 46 | 1270 |

- The ratings group by model family more than by size:
  - Qwen 7B and 14B are level at the top.
  - Gemma 4B and 12B are level in the middle.
  - Llama and Mistral are lower.
- The only clear size effect is Qwen 3B, which comes last.
- Casey (Llama 8B) was first in open_mini3 and is fifth here, so the middle of the table is still noisy.
- Moves still invalid after retries: 0% for every model.

## Strategy

Rates per player, first 10 games → last 10 games.

| Player | Honest bags | Mixed legal bags | Contraband bags | Bags opened | Honest bags opened | Score |
|---|---|---|---|---|---|---|
| Gray (Qwen 14B) | 48 → 47 | 38 → 35 | 13 → 18 | 85 → 88 | 78 → 90 | 99 → 80 |
| Ellis (Qwen 7B) | 35 → 32 | 38 → 43 | 27 → 25 | 77 → 93 | 86 → 91 | 87 → 85 |
| Harper (Gemma 12B) | 28 → 30 | 22 → 27 | 50 → 43 | 78 → 95 | 92 → 95 | 72 → 71 |
| Drew (Gemma 4B) | 18 → 23 | 43 → 50 | 38 → 27 | 82 → 92 | 79 → 100 | 72 → 63 |
| Finley (Mistral 7B) | 23 → 20 | 25 → 37 | 52 → 43 | 73 → 83 | 33 → 74 | 61 → 49 |
| Blake (Llama 3B) | 13 → 23 | 48 → 47 | 38 → 30 | 97 → 98 | 94 → 100 | 58 → 56 |
| Casey (Llama 8B) | 5 → 8 | 55 → 47 | 40 → 45 | 95 → 85 | 100 → 86 | 60 → 51 |
| Avery (Qwen 3B) | 12 → 5 | 33 → 42 | 55 → 53 | 78 → 83 | 67 → 80 | 45 → 47 |

All values are %, except Score, which is the mean score.

- The winners are the most honest traders: Gray packs 47–48% honest bags and Ellis 32–35%. The others pack 5–30%.
- The mixed-bag rule mistake is still common (22–55% of bags), even for the 12B and 14B models.
- Inspectors open fewer bags than in open_mini3 (73–97% here, 93–100% there).

## Learning

- **There is still no sign of learning, and opening goes the wrong way.**
  - Every player except Casey opens more bags in its last 10 games.
  - Opening honest bags costs the inspector coins, yet that rate also rises.
  - Honest bag rates hardly move.
- **Notes do not follow the instructions.**
  - They are 200–880 words, against the 200 asked.
  - They keep growing as they are rewritten (Blake 245 → 764 words).
- **Notes contain mistakes and repeats.**
  - Harper (Gemma 12B) writes about itself as another player: "Harper is consistently deceptive… inspections worthwhile".
  - Ellis (Qwen 7B) writes a turn-by-turn log of about 490 words that does not match the game. For example, it says Drew "declared 3 cheese, packed 3 cheese… caught lying". It holds no lessons.
  - Gray (Qwen 14B) builds a lesson list in which each opponent gets the same sentence: "X is thorough… tends to catch lies effectively".
  - Casey's final lesson is "Honesty is not the best policy", although the most honest players won.
- **What the notes get right:**
  - Gray's and Harper's notes are the most usable.
  - Gray writes "simple low-value declarations pass", and Harper "Don't underestimate the value of a simple, truthful declaration".
  - Even so, their own play does not change over the games.

## Next

- Models up to 14B do not learn from their own notes in 20 games. To test learning, a stronger model is needed (for example 32B, or Llama 70B on a full node).
- The 200-word limit has to be enforced by the code (for example with `max_tokens`), because the models ignore the instruction.
- The mixed-bag mistake is still the largest source of "lies". Showing at declaration time which cards would be confiscated could remove it.
