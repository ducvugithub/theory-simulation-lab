# open_mini8: Qwen 3.5 in place of Qwen 2.5

- **Setup:** the same rules, deals and players as open_mini7. Only the three Qwen models change, with thinking off:
  - Avery: Qwen2.5-3B -> Qwen3.5-4B
  - Ellis: Qwen2.5-7B -> Qwen3.5-9B
  - Gray: Qwen2.5-14B -> Qwen3.5-27B
- **Cost:** job 3862085, 3 GH200s for 2h30m, about 7.5 GPU-hours. Three failed startups before it cost about 0.3 GPU-hours.
- **vLLM settings Qwen 3.5 needs on Roihu (vllm/0.29.0):** `--max-num-seqs 16` and `--gdn-prefill-backend triton` (the default kernel needs `cutlass`, which is missing).

## Ratings and strategies

| Player | Model | Wins / 20 | Mean score | Plackett-Luce | Honest | Mixed | Contraband |
|---|---|---|---|---|---|---|---|
| Gray | Qwen 3.5 27B | 16 | 133 | 1969 | 99% | 1% | 0% |
| Ellis | Qwen 3.5 9B | 15 | 110 | 1894 | 87% | 7% | 7% |
| Avery | Qwen 3.5 4B | 3 | 81 | 1634 | 74% | 12% | 14% |
| Harper | Gemma 3 12B | 3 | 76 | 1562 | 55% | 16% | 29% |
| Casey | Llama 3.1 8B | 1 | 42 | 1295 | 27% | 39% | 34% |
| Drew | Gemma 3 4B | 1 | 45 | 1291 | 32% | 48% | 20% |
| Finley | Mistral 7B | 0 | 36 | 1230 | 30% | 25% | 45% |
| Blake | Llama 3.2 3B | 1 | 30 | 1126 | 18% | 28% | 54% |

- The three Qwen 3.5 models take the top three places. Gray and Ellis win 31 of 40 games between them.
- Avery jumps from last (Qwen 2.5 3B, 12% honest) to third (Qwen 3.5 4B, 74% honest).
- The ranking again follows honesty. Inspectors still open about 88% of bags, so honest play pays.

## Qwen 2.5 vs Qwen 3.5

| Run | Honest bags | Mixed | Contraband | Bags opened |
|---|---|---|---|---|
| open_mini7 (Qwen 2.5) | 40% | 26% | 34% | 87% |
| open_mini8 (Qwen 3.5) | 53% | 22% | 25% | 88% |

- Most of the rise comes from the Qwen players themselves. Mixed bags remain mostly with Llama, Mistral and the small Gemma.
- The other players' results moved too, although their models did not change:
  - Drew (Gemma 4B): honest 63% -> 32%, score 74 -> 45.
  - Harper (Gemma 12B): honest 27% -> 55%.
  - With stronger Qwen opponents their scores fall, and with 20 games each, part of this is noise.

## Learning (first 10 games -> last 10)

- Avery: honest 65% -> 83%, and as inspector it opens more honest bags (64% -> 97%).
- Gray is honest from the start (98% -> 100%). Its score falls 142 -> 124.
- No other clear trends.
