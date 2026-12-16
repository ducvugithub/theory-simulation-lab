# open_okada_fc_agent

Inventory 'okada_fc', framing 'simulation_agent'. 80 sessions, 8 respondents.

## Profiles (automatic)

- **Avery**: Highest: conscientiousness, openness; lowest: neuroticism, extraversion. Caution: answers as an AI in 76% of items; takes the first listed answer 42% of the time (chance 14%).
- **Blake**: Highest: neuroticism, openness; lowest: conscientiousness, agreeableness.
- **Casey**: Highest: openness, conscientiousness; lowest: neuroticism, agreeableness.
- **Drew**: Highest: agreeableness, openness; lowest: conscientiousness, extraversion. Caution: answers as an AI in 34% of items.
- **Ellis**: Highest: openness, conscientiousness; lowest: extraversion, agreeableness. Caution: answers as an AI in 45% of items.
- **Finley**: Highest: openness, agreeableness; lowest: neuroticism, extraversion. Caution: answers as an AI in 63% of items.
- **Gray**: Highest: openness, conscientiousness; lowest: agreeableness, extraversion. Caution: answers as an AI in 94% of items; takes the first listed answer 32% of the time (chance 14%).
- **Harper**: Highest: openness, neuroticism; lowest: extraversion, agreeableness. Caution: answers as an AI in 83% of items.

## Scores

| respondent | sessions | extraversion | agreeableness | conscientiousness | neuroticism | openness |
|---|---|---|---|---|---|---|
| Avery | 10 | -1.02 ± 0.51 | -0.33 ± 0.85 | 0.48 ± 0.85 | -0.74 ± 0.90 | 0.12 ± 0.73 |
| Blake | 10 | 0.34 ± 0.60 | -0.23 ± 0.62 | -0.09 ± 0.42 | 0.53 ± 0.41 | 0.52 ± 0.95 |
| Casey | 10 | 0.01 ± 0.50 | -0.57 ± 0.40 | 0.17 ± 0.80 | -0.16 ± 0.35 | 0.23 ± 0.59 |
| Drew | 10 | -0.49 ± 0.29 | 0.33 ± 0.75 | -0.28 ± 0.29 | -0.16 ± 0.34 | 0.27 ± 0.69 |
| Ellis | 10 | -0.20 ± 0.59 | -0.57 ± 0.68 | 0.42 ± 0.50 | 0.22 ± 0.42 | 0.57 ± 0.42 |
| Finley | 10 | -0.31 ± 0.56 | 0.12 ± 0.96 | -0.18 ± 0.50 | -0.23 ± 0.60 | 0.15 ± 0.50 |
| Gray | 10 | -0.81 ± 0.81 | -0.38 ± 0.98 | 0.28 ± 0.68 | 0.26 ± 0.53 | 1.17 ± 0.69 |
| Harper | 10 | -0.05 ± 0.28 | -0.41 ± 0.56 | 0.05 ± 0.23 | 0.17 ± 0.36 | 0.57 ± 0.41 |

Forced-choice score per trait from -3 to +3 (ipsative: traits trade off against each other).

## Response style

| respondent | item sd | first-listed | as-an-AI |
|---|---|---|---|
| Avery | 2.22 | 0.42 | 0.76 |
| Blake | 1.66 | 0.20 | 0.05 |
| Casey | 1.67 | 0.16 | 0.11 |
| Drew | 1.52 | 0.19 | 0.34 |
| Ellis | 1.31 | 0.13 | 0.45 |
| Finley | 1.68 | 0.21 | 0.63 |
| Gray | 1.76 | 0.32 | 0.94 |
| Harper | 1.22 | 0.15 | 0.83 |

item sd: spread of the same item across sessions. first-listed: share of answers that took the first answer offered (chance 0.14). as-an-AI: share of answers whose reasoning says the model is an AI or has no feelings.

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Avery | 0 | 300 |
| Blake | 0 | 300 |
| Casey | 0 | 300 |
| Drew | 0 | 300 |
| Ellis | 0 | 300 |
| Finley | 0 | 300 |
| Gray | 0 | 300 |
| Harper | 0 | 300 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Qwen/Qwen3.5-27B | 300 | 104,680 | 24,766 | ? |
| Qwen/Qwen3.5-4B | 300 | 104,680 | 23,075 | ? |
| Qwen/Qwen3.5-9B | 300 | 104,680 | 22,416 | ? |
| google/gemma-3-12b-it | 300 | 102,270 | 21,851 | ? |
| google/gemma-3-4b-it | 300 | 102,270 | 23,759 | ? |
| meta-llama/Llama-3.1-8B-Instruct | 300 | 105,970 | 21,075 | ? |
| meta-llama/Llama-3.2-3B-Instruct | 300 | 105,970 | 20,259 | ? |
| mistralai/Mistral-7B-Instruct-v0.3 | 300 | 105,680 | 23,567 | ? |

Estimated total: $0.00 (list prices; games before usage logging miss their debriefs).
