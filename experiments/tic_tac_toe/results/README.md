# Tic-tac-toe: results

Findings across all runs: [FINDINGS.md](FINDINGS.md). Each run folder has `summary.md` (the report),
`games.jsonl`, `config.json` and, for LLM runs with notes, `notes/`. The open-model `steps.jsonl`
files (every move with its reasoning) are not in git: they are on the laptop and on Roihu.

| Folder | Config | What |
|---|---|---|
| 3x3/baselines | baselines.yaml | random, greedy, perfect against each other |
| 3x3/open_k3 | open_k3.yaml | 8 open models, round robin, grid view |
| 3x3/open_k3_lines | open_k3_lines.yaml | the same, lines view |
| 3x3/open_k3_threats | open_k3_threats.yaml | the same, threats view |
| 3x3/open_k3_vs_perfect | open_k3_vs_perfect.yaml | each model vs Robin (perfect play) |
| 3x3/open_k3_smoke | open_k3_smoke.yaml | first smoke test of the job |
| 5x5/baselines_k5 | baselines_k5.yaml | scripted players, picks Robin's depth |
| 5x5/open_k5 | open_k5.yaml | 8 open models, round robin, grid view |
| 5x5/open_k5_lines | open_k5_lines.yaml | the same, lines view |
| 5x5/open_k5_threats | open_k5_threats.yaml | the same, threats view |
| 5x5/open_k5_vs_robin | open_k5_vs_robin.yaml | each model vs Robin (4 moves ahead) |
| 5x5/open_k5_verify | open_k5_verify.yaml | grid view, model checks its move against its reasoning (running) |
