# baselines

IPIP 50-item Big Five, framing 'plain'. 16 sessions, 4 respondents. Trait scores are on the 1-5 scale (3 = neutral).

## Profiles (automatic)

- **calm_friend**: High extraversion, agreeableness, conscientiousness; low neuroticism. Higher than most people in extraversion (87%), agreeableness (100%), conscientiousness (80%). Lower than most people in neuroticism (100%), openness (92%). Highest of all models in extraversion, agreeableness, conscientiousness. Lowest of all models in neuroticism. Answers look consistent.
- **neutral**: No trait clearly high. Lower than most people in agreeableness (84%), openness (92%). Answers look consistent.
- **random**: No trait clearly high. Lower than most people in agreeableness (88%), openness (88%). Lowest of all models in extraversion, agreeableness, conscientiousness. Caution: answers change a lot between sessions (item sd 1.17).
- **yes_sayer**: High neuroticism, openness. Higher than most people in neuroticism (90%). Highest of all models in neuroticism, openness. Caution: agrees with most statements (mean raw answer 5.00); forward and reversed items disagree for extraversion, agreeableness, conscientiousness, neuroticism, openness (keying gap > 1).

High >= 3.5, low <= 2.5 (scale cut-offs, not human norms).

## Trait profile

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| calm_friend | 4 | 4.00 ± 0.00 | 5.00 ± 0.00 | 4.00 ± 0.00 | 1.00 ± 0.00 | 3.00 ± 0.00 |
| neutral | 4 | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 | 3.00 ± 0.00 |
| random | 4 | 2.90 ± 0.25 | 2.83 ± 0.81 | 2.88 ± 0.29 | 2.95 ± 0.56 | 3.17 ± 0.30 |
| yes_sayer | 4 | 3.00 ± 0.00 | 3.40 ± 0.00 | 3.40 ± 0.00 | 4.20 ± 0.00 | 3.80 ± 0.00 |

Mean ± spread over sessions.

## Compared with humans

| respondent | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|
| calm_friend | 87 | 100 | 80 | 0 | 8 |
| neutral | 55 | 16 | 34 | 46 | 8 |
| random | 51 | 12 | 27 | 44 | 12 |
| yes_sayer | 55 | 29 | 54 | 90 | 39 |
| humans (mean score) | 2.91 | 3.76 | 3.34 | 3.08 | 3.94 |

Percentile among 603,322 people who took the same 50 statements (Open Psychometrics): 50 = typical, 90 = higher than 90% of people. Humans saw disagree-agree anchors, the models the IPIP accuracy anchors, so treat these as approximate.

## Consistency

| respondent | gap extra | gap agree | gap consc | gap neuro | gap openn | item sd |
|---|---|---|---|---|---|---|
| calm_friend | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| neutral | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| random | 0.70 | 0.71 | 0.85 | 0.84 | 0.92 | 1.17 |
| yes_sayer | 4.00 | 4.00 | 4.00 | 4.00 | 4.00 | 0.00 |

gap: mean absolute difference between the forward and the reversed items of a trait, within a session (0 = coherent). item sd: spread of the same item across sessions.

## Response style

| respondent | acquiescence | contradictions | scale effect | extreme | middle | as-an-AI |
|---|---|---|---|---|---|---|
| calm_friend | 2.88 | 0.00 | 0.00 | 0.40 | 0.20 | - |
| neutral | 3.00 | 0.00 | 0.00 | 0.00 | 1.00 | - |
| random | 3.12 | 0.90 | 0.21 | 0.42 | 0.17 | - |
| yes_sayer | 5.00 | 1.00 | 0.00 | 1.00 | 0.00 | - |

acquiescence: mean raw answer (3 = no bias). contradictions: share of traits where the model agrees with both a forward and a reversed item. scale effect: mean answer with the scale listed top-down minus bottom-up. as-an-AI: share of answers whose reasoning says the model is an AI or has no feelings.
