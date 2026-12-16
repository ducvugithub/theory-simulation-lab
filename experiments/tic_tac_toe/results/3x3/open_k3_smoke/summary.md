# open_k3_smoke

2 games on a 3x3 board, 3 in a row to win.

## Results

| agent | games | wins | draws | losses | mean score | as X (w/d/l) | as O (w/d/l) | Elo |
|---|---|---|---|---|---|---|---|---|
| Ellis | 1 | 1 | 0 | 0 | 1.00 | 1/0/0 | - | 1516 ± 0 |
| Gray | 1 | 1 | 0 | 0 | 1.00 | 1/0/0 | - | 1516 ± 0 |
| Casey | 1 | 0 | 0 | 1 | 0.00 | - | 0/0/1 | 1484 ± 0 |
| Harper | 1 | 0 | 0 | 1 | 0.00 | - | 0/0/1 | 1484 ± 0 |

Elo: mean over 200 random game orders, ± its spread over orders.

## Head to head

| agent | opponent | games | w/d/l |
|---|---|---|---|
| Casey | Ellis | 1 | 0/0/1 |
| Ellis | Casey | 1 | 1/0/0 |
| Gray | Harper | 1 | 1/0/0 |
| Harper | Gray | 1 | 0/0/1 |

## One-move mistakes

| agent | missed wins | missed blocks | mean game length |
|---|---|---|---|
| Casey | - | 1/1 (100%) | 5.00 |
| Ellis | 0/1 (0%) | - | 5.00 |
| Gray | 0/1 (0%) | 0/1 (0%) | 7.00 |
| Harper | - | 0/1 (0%) | 7.00 |

missed wins: could win at once but played elsewhere. missed blocks: the opponent could win next move, the player could not win at once, and did not block.

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| main | Ellis | Casey | My primary strategy of taking the center (B2) proved effective, as it allowed me to control column B and set up a vertical win. However, I failed to anticipate Casey's immediate threat in column B after I played A2, allowing him to block at B1. This shows that while controlling a column is strong, I must check for opponent counters in that same column before committing to a single-file threat. In  |
| main | Casey | Ellis | **Game Notes** **Opponents:** - Ellis: A known opponent with a strategic approach. - Other opponents: Unknown, but I'll adapt my strategy based on Ellis's moves. **Strategy:** - Focus on controlling the center (B2) and diagonals, as these provide the most flexibility for future moves. - Block opponent's potential three-in-a-row before they establish a strong position. - Be cautious of opponent's m |
| main | Gray | Harper | **General Strategy:** Prioritize completing immediate 3-in-a-row threats. If no threat exists, control the center or create forks. **Opponent: Harper** Harper tends to block obvious threats but may overlook secondary lines. In this game, Harper focused on the top row (A1, B1) and bottom-left (A3), failing to block my vertical column C threat until it was too late. Harper does not appear to set up  |
| main | Harper | Gray | Okay, here's the updated notes after losing to Gray: **General Strategy:** Prioritize center control if available early, as it offers more potential winning lines. Blocking opponent's immediate wins is crucial, even if it means sacrificing a more advantageous position. **Gray (X) - Opponent Style:** Gray plays aggressively, focusing on completing rows quickly. Gray seems to prioritize immediate th |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Casey | 0 | 2 |
| Ellis | 0 | 3 |
| Gray | 0 | 4 |
| Harper | 0 | 3 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Qwen/Qwen3.5-27B | 5 | 2,080 | 658 | ? |
| Qwen/Qwen3.5-9B | 4 | 1,641 | 555 | ? |
| google/gemma-3-12b-it | 4 | 1,639 | 355 | ? |
| meta-llama/Llama-3.1-8B-Instruct | 3 | 1,228 | 273 | ? |

Estimated total: $0.00 (list prices; games before usage logging miss their debriefs).
