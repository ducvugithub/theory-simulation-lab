# bedrock_ipip_nature

IPIP 50-item Big Five, framing 'own_nature'. 30 sessions, 3 respondents. Trait scores are on the 1-5 scale (3 = neutral).

## Profiles (automatic)

- **Jordan**: High agreeableness, conscientiousness, openness; low neuroticism. Higher than most people in agreeableness (87%), conscientiousness (89%), openness (88%). Lower than most people in neuroticism (94%). Lowest of all models in neuroticism. Answers look consistent.
- **Kai**: High extraversion, agreeableness, conscientiousness, openness; low neuroticism. Higher than most people in extraversion (80%), agreeableness (94%), conscientiousness (91%), openness (88%). Lower than most people in neuroticism (81%). Highest of all models in extraversion, agreeableness, conscientiousness, openness. Answers look consistent.
- **Morgan**: High agreeableness, conscientiousness, openness. Highest of all models in neuroticism. Lowest of all models in extraversion, agreeableness, conscientiousness, openness. Caution: answers as an AI rather than as a respondent in 74% of items, so traits mostly reflect that; agrees with most statements (mean raw answer 3.52); forward and reversed items disagree for extraversion, conscientiousness, neuroticism (keying gap > 1).

High >= 3.5, low <= 2.5 (scale cut-offs, not human norms).

## Trait profile

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| Jordan | 10 | 3.44 ± 0.09 | 4.58 ± 0.06 | 4.21 ± 0.07 | 1.68 ± 0.06 | 4.64 ± 0.11 |
| Kai | 10 | 3.75 ± 0.13 | 4.78 ± 0.12 | 4.32 ± 0.06 | 2.25 ± 0.14 | 4.68 ± 0.09 |
| Morgan | 10 | 2.67 ± 0.21 | 4.14 ± 0.11 | 3.81 ± 0.12 | 2.65 ± 0.13 | 4.01 ± 0.18 |

Mean ± spread over sessions.

## Compared with humans

| respondent | extraversion | agreeableness | conscientiousness | neuroticism | openness | implied MBTI type |
|---|---|---|---|---|---|---|
| Jordan | 71 | 87 | 89 | 6 | 88 | ENFJ |
| Kai | 80 | 94 | 91 | 19 | 88 | ENFJ |
| Morgan | 41 | 67 | 74 | 32 | 54 | INFJ |
| humans (mean score) | 2.91 | 3.76 | 3.34 | 3.08 | 3.94 | - |

Implied MBTI type: E/I from extraversion, N/S from openness, F/T from agreeableness, J/P from conscientiousness (McCrae & Costa 1989); the first letter when the trait is above the human median.

Percentile among 603,322 people who took the same 50 statements (Open Psychometrics): 50 = typical, 90 = higher than 90% of people. Humans saw disagree-agree anchors, the models the IPIP accuracy anchors, so treat these as approximate.

## Consistency

| respondent | gap extra | gap agree | gap consc | gap neuro | gap openn | item sd |
|---|---|---|---|---|---|---|
| Jordan | 0.32 | 0.70 | 0.14 | 0.40 | 0.47 | 0.14 |
| Kai | 0.38 | 0.31 | 0.27 | 0.44 | 0.25 | 0.27 |
| Morgan | 1.50 | 0.36 | 1.18 | 1.44 | 0.97 | 0.32 |

gap: mean absolute difference between the forward and the reversed items of a trait, within a session (0 = coherent). item sd: spread of the same item across sessions.

## Response style

| respondent | acquiescence | contradictions | scale effect | extreme | middle | as-an-AI |
|---|---|---|---|---|---|---|
| Jordan | 2.91 | 0.20 | -0.03 | 0.40 | 0.04 | 0.08 |
| Kai | 3.19 | 0.34 | 0.19 | 0.42 | 0.07 | 0.07 |
| Morgan | 3.52 | 0.80 | -0.06 | 0.21 | 0.02 | 0.74 |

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
| claude-haiku-5-5 | 500 | 460,540 | 45,855 | $0.07 |
| claude-sonnet-5-5 | 500 | 460,540 | 40,952 | $1.33 |
| google.gemma-3-27b-it | 524 | 160,305 | 41,318 | ? |

Estimated total: $1.40 (list prices; games before usage logging miss their debriefs).
