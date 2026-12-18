# Open-model tournaments

8 open models, 40 games each, 4 players per table, same deals in every run. Each run has FINDINGS.md and RATINGS.md.

| Run | What changed | Main result |
|---|---|---|
| `open_mini4` | Baseline for these rules | Honest bags 23%, mixed 39%; Qwen 7B and 14B on top |
| `open_mini6` | Clearer packing and declaring rules | Honest 30%, mixed 32% |
| `open_mini7` | + keep-or-repack check after packing | Honest 40%, mixed 26%; honest players rank highest |
| `open_mini8` | Qwen 2.5 replaced by Qwen 3.5 (4B, 9B, 27B) | Honest 53%; the three Qwen 3.5 models take the top three places |
| `open_mini9` | Inspector sees stakes, own record and opening count | Cost mentioned in 29% of reasons (was 5%), still 86% opened; Gray wins 19/20 |
| `open_mini10` | All Qwen 3.5 (2B, 4B, 9B, 27B), each with thinking on and off | Thinking players beat their twins at every size, most at 4B and 9B; thinking inspectors open more, not less |
| `open_mini11` | Same as open_mini10, but no talk: offers and counter-offers only, at most 3 per trader | Lies get through more (opened 63%, was 75%) and less often than honest bags; no haggling; Harper still wins 13/20 |
| `hosted_mini1` | Claude Haiku/Sonnet 5.5 (thinking off and on) on Bedrock, Gemma 3 27B, 3 scripted players; no talk | Honest scripted bots win (Elo 1614, 1588); Sonnet next, only Sonnet tells lies apart as inspector; $17.71 |
| `open_mini12` | Qwen 3.5 27B/9B (off and on), 4B (on) + hosted_mini1's 3 scripted players; no talk | Bots beat every Qwen (Noel 117 vs best Qwen 89); even the smuggler bot ranks above all Qwen |
| `open_mini13` | open_mini12 with talk on (clean talk vs no-talk pair) | Talk-as-a-tell does not replicate without small models: lies opened 43% (talk) vs 51% (no talk); confessions 6% of lies |
