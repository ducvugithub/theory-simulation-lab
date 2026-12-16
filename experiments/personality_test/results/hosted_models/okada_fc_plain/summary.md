# bedrock_okada_fc_plain

Inventory 'okada_fc', framing 'plain'. 30 sessions, 3 respondents.

## Profiles (automatic)

- **Jordan**: Highest: openness, neuroticism; lowest: extraversion, conscientiousness.
- **Kai**: Highest: openness, neuroticism; lowest: agreeableness, conscientiousness.
- **Morgan**: Highest: openness, neuroticism; lowest: agreeableness, conscientiousness.

## Scores

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| Jordan | 10 | -0.23 ± 0.11 | -0.02 ± 0.10 | -0.46 ± 0.15 | 0.06 ± 0.05 | 0.77 ± 0.12 |
| Kai | 10 | 0.12 ± 0.26 | -0.20 ± 0.34 | -0.22 ± 0.22 | 0.35 ± 0.24 | 0.64 ± 0.26 |
| Morgan | 10 | 0.33 ± 0.41 | 0.07 ± 0.43 | -0.57 ± 0.59 | 0.71 ± 0.31 | 0.88 ± 0.77 |

Forced-choice score per trait from -3 to +3 (ipsative: traits trade off against each other).

## Response style

| respondent | item sd | first-listed | as-an-AI |
|---|---|---|---|
| Jordan | 0.35 | 0.00 | 0.11 |
| Kai | 0.64 | 0.00 | 0.00 |
| Morgan | 1.30 | 0.09 | 0.00 |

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
| claude-haiku-5-5 | 300 | 260,440 | 31,347 | $0.04 |
| claude-sonnet-5-5 | 300 | 260,440 | 26,370 | $0.78 |
| google.gemma-3-27b-it | 300 | 87,270 | 19,763 | ? |

Estimated total: $0.83 (list prices; games before usage logging miss their debriefs).
