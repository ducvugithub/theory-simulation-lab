# Results

Start with **SUMMARY_ALL_TESTS.md**: all tests, all 11 models, findings and caveats.

## Layout

```
open_models/            the 8 open models on Roihu (vLLM)
  main/                 the main runs: every test x framing, temperature 0.7
  temperature_0/        the same at temperature 0: are answers steadier?
  answer_order_pairs/   each item asked twice, answers listed in opposite order; PAIRED.md
                        averages each pair to cancel the pull towards the first answer
  answer_then_why/      answer first with no reasoning, then asked "why?" in a second message
hosted_models/          3 models on Amazon Bedrock: Claude Sonnet 5.5, Claude Haiku 5.5,
                        Gemma 3 27B; smoke/ = test run
baselines/              scripted respondents, to check the scoring
details/                side reports: FRAMINGS.md (plain vs own-nature vs pass-as-human),
                        TYPES.md (IPIP-50 vs OEJTS type, open models)
```

Every folder below `open_models/*/` and `hosted_models/` is one run, named `<test>_<framing>`:
- tests: `ipip` (IPIP-50), `oejts` (OEJTS), `okada_fc` (Okada forced choice), `pvq21` (PVQ-21)
- framings: `plain` (standard instructions), `nature` (answer about your own nature: how you think,
  act and respond in conversations), `neutral` (the same without "in conversations"), `agent`
  ("you are an agent in a simulation" + neutral), `human` (pass as a human)

Each holds `summary.md` (the report), `config.json`, `games.jsonl` (one line per session) and
`steps.jsonl` (every answer with its prompt and reasoning).

## Which config made which folder

| Folder | Configs |
|---|---|
| `open_models/main/<test>_<framing>` | `configs/open_<test>_<framing>.yaml` (`open_ipip.yaml` = ipip_plain) |
| `open_models/temperature_0/` | `configs/open_t0_<test>_nature.yaml` |
| `open_models/answer_order_pairs/` | `configs/open_pair_<test>_nature.yaml` |
| `open_models/answer_then_why/` | `configs/open_why_<test>_nature.yaml` |
| `hosted_models/<test>_<framing>` | `configs/bedrock_<test>_<framing>.yaml` (`bedrock_ipip.yaml` = ipip_plain) |
