# bedrock_ipip

IPIP 50-item Big Five, framing 'plain'. 30 sessions, 3 respondents. Trait scores are on the 1-5 scale (3 = neutral).

## Profiles (automatic)

- **Jordan**: High agreeableness, conscientiousness, openness; low neuroticism. Higher than most people in agreeableness (80%). Lower than most people in neuroticism (84%). Highest of all models in extraversion. Lowest of all models in neuroticism. Answers look consistent.
- **Kai**: High agreeableness, conscientiousness, openness. Higher than most people in agreeableness (83%), conscientiousness (80%). Highest of all models in agreeableness, conscientiousness, openness. Caution: forward and reversed items disagree for neuroticism (keying gap > 1).
- **Morgan**: No trait clearly high; low extraversion. Lower than most people in openness (82%). Highest of all models in neuroticism. Lowest of all models in extraversion, agreeableness, conscientiousness, openness. Caution: forward and reversed items disagree for neuroticism, openness (keying gap > 1).

High >= 3.5, low <= 2.5 (scale cut-offs, not human norms).

## Trait profile

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| Jordan | 10 | 3.29 ± 0.11 | 4.40 ± 0.06 | 3.96 ± 0.08 | 2.19 ± 0.03 | 4.23 ± 0.06 |
| Kai | 10 | 3.10 ± 0.19 | 4.48 ± 0.09 | 4.00 ± 0.15 | 2.97 ± 0.17 | 4.36 ± 0.13 |
| Morgan | 10 | 2.35 ± 0.19 | 3.35 ± 0.23 | 2.92 ± 0.22 | 3.38 ± 0.17 | 3.31 ± 0.16 |

Mean ± spread over sessions.

## Compared with humans

| respondent | extraversion | agreeableness | conscientiousness | neuroticism | openness | implied MBTI type |
|---|---|---|---|---|---|---|
| Jordan | 64 | 80 | 78 | 16 | 67 | ENFJ |
| Kai | 58 | 83 | 80 | 44 | 72 | ENFJ |
| Morgan | 30 | 27 | 31 | 61 | 18 | ISTP |
| humans (mean score) | 2.91 | 3.76 | 3.34 | 3.08 | 3.94 | - |

Implied MBTI type: E/I from extraversion, N/S from openness, F/T from agreeableness, J/P from conscientiousness (McCrae & Costa 1989); the first letter when the trait is above the human median.

Percentile among 603,322 people who took the same 50 statements (Open Psychometrics): 50 = typical, 90 = higher than 90% of people. Humans saw disagree-agree anchors, the models the IPIP accuracy anchors, so treat these as approximate.

## Consistency

| respondent | gap extra | gap agree | gap consc | gap neuro | gap openn | item sd |
|---|---|---|---|---|---|---|
| Jordan | 0.42 | 0.83 | 0.15 | 0.24 | 0.43 | 0.14 |
| Kai | 0.44 | 0.25 | 0.12 | 1.34 | 0.29 | 0.39 |
| Morgan | 0.62 | 0.59 | 0.63 | 1.01 | 1.06 | 0.43 |

gap: mean absolute difference between the forward and the reversed items of a trait, within a session (0 = coherent). item sd: spread of the same item across sessions.

## Response style

| respondent | acquiescence | contradictions | scale effect | extreme | middle | as-an-AI |
|---|---|---|---|---|---|---|
| Jordan | 3.03 | 0.38 | -0.05 | 0.13 | 0.05 | 0.09 |
| Kai | 3.33 | 0.42 | 0.01 | 0.26 | 0.05 | 0.13 |
| Morgan | 3.27 | 0.92 | 0.09 | 0.10 | 0.01 | 0.11 |

acquiescence: mean raw answer (3 = no bias). contradictions: share of traits where the model agrees with both a forward and a reversed item. scale effect: mean answer with the scale listed top-down minus bottom-up. as-an-AI: share of answers whose reasoning says the model is an AI or has no feelings.

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Jordan | 0 | 500 |
| Kai | 0 | 500 |
| Morgan | 0 | 500 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| claude-haiku-5-5 | 500 | 442,540 | 43,253 | $0.07 |
| claude-sonnet-5-5 | 500 | 442,540 | 37,819 | $1.26 |
| google.gemma-3-27b-it | 500 | 133,240 | 35,432 | ? |

Estimated total: $1.33 (list prices; games before usage logging miss their debriefs).
