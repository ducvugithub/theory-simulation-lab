# bedrock_okada_fc_nature

Inventory 'okada_fc', framing 'own_nature'. 30 sessions, 3 respondents.

## Profiles (automatic)

- **Jordan**: Highest: openness, agreeableness; lowest: extraversion, conscientiousness.
- **Kai**: Highest: openness, neuroticism; lowest: agreeableness, conscientiousness.
- **Morgan**: Highest: openness, conscientiousness; lowest: extraversion, agreeableness. Caution: answers as an AI in 53% of items.

## Scores

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| Jordan | 10 | -0.12 ± 0.22 | 0.11 ± 0.17 | -0.76 ± 0.15 | 0.02 ± 0.07 | 0.79 ± 0.11 |
| Kai | 10 | 0.28 ± 0.22 | -0.14 ± 0.14 | -0.42 ± 0.21 | 0.39 ± 0.25 | 0.67 ± 0.20 |
| Morgan | 10 | -0.20 ± 0.35 | -0.42 ± 0.35 | 0.02 ± 0.31 | -0.04 ± 0.33 | 0.56 ± 0.42 |

Forced-choice score per trait from -3 to +3 (ipsative: traits trade off against each other).

## Response style

| respondent | item sd | first-listed | as-an-AI |
|---|---|---|---|
| Jordan | 0.38 | 0.00 | 0.07 |
| Kai | 0.61 | 0.01 | 0.05 |
| Morgan | 0.99 | 0.08 | 0.53 |

item sd: spread of the same item across sessions. first-listed: share of answers that took the first answer offered (chance 0.14). as-an-AI: share of answers whose reasoning says the model is an AI or has no feelings.

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Jordan | 0 | 300 |
| Kai | 0 | 300 |
| Morgan | 0 | 300 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| claude-haiku-5-5 | 300 | 276,340 | 34,920 | $0.05 |
| claude-sonnet-5-5 | 300 | 276,340 | 29,544 | $0.85 |
| google.gemma-3-27b-it | 300 | 101,070 | 22,896 | ? |

Estimated total: $0.89 (list prices; games before usage logging miss their debriefs).
