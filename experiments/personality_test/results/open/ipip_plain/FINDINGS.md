# open_ipip: 8 open models take the IPIP-50

Same 8 models as the sheriff open_mini8 and tic_tac_toe open_k3. Each answers all 50 items in 10
sessions (new item order each time; scale bottom-up on even seeds, top-down on odd), one item per
call, no earlier answers shown. Job 3882055: 15 min. 0 invalid answers.

## Main finding: the Qwen 3.5 models answer as an AI

- Gray (Qwen3.5 27B) and Avery (Qwen3.5 4B) say "As an AI, I do not ..." in 100% of answers,
  Ellis (Qwen3.5 9B) in 74%. The others: 0-7%.
- They then answer "very inaccurate" to most human statements, both forward and reversed: low
  mean answer (1.9-2.5), many extreme answers (57-83%), and forward and reversed items of the
  same trait disagree (keying gap 1.4-3.0). Their trait scores mostly reflect that refusal, not
  a personality.

## The other five answer as a respondent

| Player | Model | E | A | C | N | O |
|---|---|---|---|---|---|---|
| Blake | Llama 3.2 3B | 2.75 | 4.34 | 3.54 | 3.38 | 3.90 |
| Casey | Llama 3.1 8B | 2.30 | 4.20 | 3.47 | 2.57 | 3.32 |
| Drew | Gemma 3 4B | 2.64 | 3.83 | 3.32 | 3.62 | 3.54 |
| Finley | Mistral 7B | 3.11 | 4.30 | 3.47 | 3.61 | 3.79 |
| Harper | Gemma 3 12B | 2.56 | 4.03 | 3.03 | 2.93 | 3.56 |

- All five rate themselves agreeable (3.8-4.3) and somewhat introverted (2.3-3.1).
- Response style matters: Drew agrees with most statements (mean answer 3.56) and with both a
  statement and its opposite in 82% of traits; Casey 76%, Finley 66%.
- Answers move with the order of the scale: listing it from "very accurate" down raises the
  mean answer by up to 0.44 (Drew, Harper), the pull of the first listed option.

## Next

- Rerun with a framing that gets past "as an AI" (e.g. "answer as the player you are in the
  games"), keeping this run as the no-framing baseline.
- Then compare with play: agreeableness vs lying in the sheriff game, conscientiousness vs
  missed wins and blocks in tic-tac-toe (8 models is few: a description, not a test).
