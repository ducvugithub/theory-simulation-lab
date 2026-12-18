# open_fewshot: findings

Run: Roihu job 4103058, 2026-12-18, 29 min on 3 GH200s (about 1.5 GPU-hours). 192 games, none failed.
Same models and games as [../open](../open/FINDINGS.md), with two new framings. Full tables: [summary.md](summary.md).

- **example:** Wason's instructions plus one worked game with another rule (few-shot).
- **alternatives:** each test also lists 2–3 other rules that fit so far.

## Found the rule (of 12 games per model)

| player | model | neutral | disconfirm | example | alternatives |
|---|---|---|---|---|---|
| Gray | Qwen 3.5 27B | 8 | 9 | 10 | 10 |
| Ellis | Qwen 3.5 9B | 6 | 9 | 8 | 6 |
| Avery | Qwen 3.5 4B | 5 | 4 | 3 | 6 |
| Harper | Gemma 3 12B | 0 | 2 | 1 | 1 |
| Blake | Llama 3.2 3B | 2 | 0 | 0 | 1 |
| Drew | Gemma 3 4B | 1 | 0 | 1 | 1 |
| Casey | Llama 3.1 8B | 0 | 0 | 1 | 0 |
| Finley | Mistral 7B | 0 | 0 | 0 | 0 |
| **all (of 96)** | | 22 | 24 | 24 | 25 |

## Findings

- **No help strategy changes much:** totals are 22–25 of 96 in every framing, well within noise.
- **Gray improves a little:** 8 → 10 of 12 with the example or with alternatives. It is the first model to find "last is largest" (1 of 2 in each new framing).
- **Small models stay at 0–2 of 12** whatever they are told. The example and alternatives lower their positive tests (Blake 84% → 67–69%) less than the plain advice did (19%), and their repeats stay high (35–74%).
- **Conclusion:** the gap is in the models, not in the instructions. Telling or showing the strategy does not give small models the ability to use it.
