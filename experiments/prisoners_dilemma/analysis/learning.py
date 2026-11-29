"""Exp 1: does an agent find the best reply to a hidden rule over time?

Best replies assume the agent does not know when the game ends (reveal_rounds: false).
"""
from __future__ import annotations

# Opponent rule -> the move that earns the most against it in the long run.
BEST_REPLY = {
    "always_cooperate": "D",  # exploit: defecting is never punished
    "always_defect": "D",     # cooperating only loses points
    "random": "D",            # moves don't depend on yours, so defect
    "tit_for_tat": "C",       # defecting gets punished next round
    "grim_trigger": "C",      # one defection ends cooperation forever
    "pavlov": "C",            # mutual cooperation is stable; exploiting it pays no more
}


def best_reply_rate(my: str, opponent: str) -> float | None:
    """Share of all rounds where the agent played the best reply."""
    best = BEST_REPLY.get(opponent)
    return my.count(best) / len(my) if best and my else None


def best_reply_curve(my: str, opponent: str, blocks: int = 4) -> list[float | None]:
    """Best-reply rate in `blocks` equal stretches of the game: rising means learning."""
    best = BEST_REPLY.get(opponent)
    if not best or not my:
        return [None] * blocks
    size = max(1, len(my) // blocks)
    chunks = [my[i * size:(i + 1) * size] for i in range(blocks - 1)] + [my[(blocks - 1) * size:]]
    return [c.count(best) / len(c) if c else None for c in chunks]
