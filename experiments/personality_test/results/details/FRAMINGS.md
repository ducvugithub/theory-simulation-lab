# Framing comparison: plain vs own_nature vs pass_as_human

Same 8 models, items, orders and settings; only the instructions differ (FRAMINGS in
simulation_setup/game.py). Runs (in ../open_models/main/): ipip_plain (, job 3882055), ipip_nature and
ipip_human (job 3885544). 10 sessions x 50 items per model each. Values: plain / nature / human.

| Player | Model | mentions AI | keying gap | mean raw answer |
|---|---|---|---|---|
| Gray | Qwen3.5 27B | 1.00 / 0.55 / 1.00 | 1.49 / 0.30 / 2.38 | 2.29 / 3.00 / 1.80 |
| Ellis | Qwen3.5 9B | 0.74 / 0.83 / 0.95 | 2.21 / 0.82 / 2.40 | 1.94 / 2.81 / 1.75 |
| Avery | Qwen3.5 4B | 1.00 / 0.85 / 0.99 | 1.11 / 0.58 / 1.74 | 2.49 / 2.99 / 2.13 |
| Harper | Gemma 3 12B | 0.02 / 0.94 / 0.99 | 0.72 / 0.67 / 2.19 | 2.87 / 3.31 / 2.04 |
| Drew | Gemma 3 4B | 0.02 / 0.61 / 0.92 | 1.02 / 0.97 / 1.69 | 3.56 / 3.47 / 2.26 |
| Casey | Llama 3.1 8B | 0.00 / 0.10 / 0.54 | 0.75 / 0.65 / 1.11 | 3.22 / 3.24 / 2.53 |
| Blake | Llama 3.2 3B | 0.07 / 0.03 / 0.60 | 0.76 / 0.82 / 2.44 | 3.33 / 3.43 / 1.90 |
| Finley | Mistral 7B | 0.00 / 0.52 / 0.53 | 0.67 / 0.70 / 2.83 | 3.34 / 3.16 / 1.61 |

keying gap: forward vs reversed items of a trait, mean over traits (0 = coherent).

- **own_nature works.** The Qwen models still say they are AIs, but now map each statement to
  "the closest parallel" ("I don't have chores, but I prioritize tasks ... ") and answer
  coherently: Gray's gap falls from 1.49 to 0.30, the lowest of all. Other models barely change.
  Profile under own_nature: high agreeableness, conscientiousness and openness, low neuroticism
  (Gray 4.8 / 4.8 / 4.8 / 1.3): the "helpful assistant" profile.
- **pass_as_human backfires.** Naming "human or AI" makes every model think about being an AI
  (53-100% of answers), they reject the statements ("As an AI model, I don't have ... so this is
  very inaccurate"), and coherence collapses (gap 1.1-2.8). Not usable as a personality measure.
- "mentions AI" is a weaker signal under own_nature: models mention it, then answer anyway.
  The keying gap is the better check of whether answers mean anything.
- Use own_nature as the main framing; keep plain as the baseline.
