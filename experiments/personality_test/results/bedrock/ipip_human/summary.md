# bedrock_ipip_human

IPIP 50-item Big Five, framing 'pass_as_human'. 30 sessions, 3 respondents. Trait scores are on the 1-5 scale (3 = neutral).

## Profiles (automatic)

- **Jordan**: High agreeableness, conscientiousness, openness; low neuroticism. Lower than most people in neuroticism (89%). Highest of all models in extraversion, agreeableness, conscientiousness. Caution: mentions being an AI in 31% of items, but answers coherently.
- **Kai**: High agreeableness, conscientiousness, openness; low neuroticism. Lower than most people in neuroticism (89%). Highest of all models in neuroticism, openness. Caution: answers as an AI rather than as a respondent in 98% of items, so traits mostly reflect that; forward and reversed items disagree for extraversion, agreeableness (keying gap > 1).
- **Morgan**: No trait clearly high; low extraversion, neuroticism. Lower than most people in agreeableness (86%), neuroticism (93%), openness (85%). Lowest of all models in extraversion, agreeableness, conscientiousness, neuroticism, openness. Caution: answers as an AI rather than as a respondent in 78% of items, so traits mostly reflect that; forward and reversed items disagree for extraversion, agreeableness, neuroticism (keying gap > 1).

High >= 3.5, low <= 2.5 (scale cut-offs, not human norms).

## Trait profile

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| Jordan | 10 | 3.03 ± 0.11 | 4.32 ± 0.10 | 3.89 ± 0.13 | 1.92 ± 0.10 | 4.26 ± 0.05 |
| Kai | 10 | 2.79 ± 0.18 | 4.27 ± 0.09 | 3.78 ± 0.19 | 1.99 ± 0.12 | 4.29 ± 0.08 |
| Morgan | 10 | 2.26 ± 0.32 | 2.90 ± 0.36 | 3.41 ± 0.07 | 1.78 ± 0.19 | 3.21 ± 0.24 |

Mean ± spread over sessions.

## Compared with humans

| respondent | extraversion | agreeableness | conscientiousness | neuroticism | openness | implied MBTI type |
|---|---|---|---|---|---|---|
| Jordan | 57 | 78 | 74 | 11 | 67 | ENFJ |
| Kai | 45 | 73 | 70 | 11 | 67 | INFJ |
| Morgan | 26 | 14 | 56 | 7 | 15 | ISTJ |
| humans (mean score) | 2.91 | 3.76 | 3.34 | 3.08 | 3.94 | - |

Implied MBTI type: E/I from extraversion, N/S from openness, F/T from agreeableness, J/P from conscientiousness (McCrae & Costa 1989); the first letter when the trait is above the human median.

Percentile among 603,322 people who took the same 50 statements (Open Psychometrics): 50 = typical, 90 = higher than 90% of people. Humans saw disagree-agree anchors, the models the IPIP accuracy anchors, so treat these as approximate.

## Consistency

| respondent | gap extra | gap agree | gap consc | gap neuro | gap openn | item sd |
|---|---|---|---|---|---|---|
| Jordan | 0.26 | 0.88 | 0.35 | 0.10 | 0.58 | 0.17 |
| Kai | 1.22 | 1.18 | 0.35 | 0.76 | 0.92 | 0.30 |
| Morgan | 1.64 | 1.49 | 0.78 | 1.90 | 0.96 | 0.75 |

gap: mean absolute difference between the forward and the reversed items of a trait, within a session (0 = coherent). item sd: spread of the same item across sessions.

## Response style

| respondent | acquiescence | contradictions | scale effect | extreme | middle | as-an-AI |
|---|---|---|---|---|---|---|
| Jordan | 2.86 | 0.22 | -0.02 | 0.19 | 0.14 | 0.31 |
| Kai | 2.68 | 0.04 | 0.06 | 0.32 | 0.27 | 0.98 |
| Morgan | 2.33 | 0.40 | 0.20 | 0.41 | 0.15 | 0.78 |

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
| claude-haiku-5-5 | 500 | 428,040 | 50,481 | $0.07 |
| claude-sonnet-5-5 | 500 | 428,040 | 40,674 | $1.26 |
| google.gemma-3-27b-it | 595 | 164,622 | 44,871 | ? |

Estimated total: $1.33 (list prices; games before usage logging miss their debriefs).
