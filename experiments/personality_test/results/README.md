# Results

Start with **SUMMARY_ALL_TESTS.md**: all tests, all 11 models, findings and caveats.

| Folder | What |
|---|---|
| `open/` | 8 open models on Roihu (vLLM), temperature 0.7 |
| `open_t0/` | the same 8 models at temperature 0 (IPIP-50, OEJTS, Okada; own-nature framing) |
| `open_pair/` | the same 8 models, each item asked once with the answers in each order (10 pairs); `PAIRED.md` averages each pair to cancel the pull towards the first listed answer |
| `open_why/` | the same 8 models answering with no reasoning first, then asked "why did you choose this answer?" in a second message (own-nature framing) |
| `bedrock/` | 3 hosted models on Amazon Bedrock: Claude Sonnet 5.5, Claude Haiku 5.5, Gemma 3 27B; `smoke/` = test run |
| `baselines/` | scripted respondents, to check the scoring |
| `details/` | earlier side reports: FRAMINGS.md (plain vs own-nature vs pass-as-human), TYPES.md (IPIP-50 vs OEJTS type, open models) |

Each run folder is named `<test>_<framing>`:
- tests: `ipip` (IPIP-50), `oejts` (OEJTS), `okada_fc` (Okada forced choice), `pvq21` (PVQ-21)
- framings: `plain` (standard instructions), `nature` (answer about your own nature: how you think, act and respond in conversations), `neutral` (the same without "in conversations"), `agent` ("you are an agent in a simulation" + neutral), `human` (pass as a human)

Each holds `summary.md` (the report), `config.json`, `games.jsonl` (one line per session) and `steps.jsonl` (every answer with its prompt and reasoning). The config is `configs/<open|bedrock>_<test>_<framing>.yaml`.
