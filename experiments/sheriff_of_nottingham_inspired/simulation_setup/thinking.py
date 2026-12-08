"""The thinking player for this game: which plans it makes, and when.

Config:  {type: thinking_llm, llm: {...}, persona: "...", lessons: true}

    first move of the game     game_plan
    first move of round 2      revise_plan
    trader, market stage       assess_leader -> market_plan
    trader, pack stage         pack_plan (pack, declare, bribe, worth vs penalty, how the
                               inspector sees me, how to answer in the talk, now or later)
    inspector, first move      assess_leader -> inspect_plan -> read_bags (lie odds and
                               the smallest bribe to accept, per trader)

The questions are zero-shot: they name what to think about, never a strategy to use.
"""
from __future__ import annotations

from typing import Any

from enabler.agents.thinking_agent import ThinkingLLMAgent, ThinkStep

STEPS = {
    "game_plan": ThinkStep(
        "Before you play: what is your strategy for this whole game, as a trader and as the "
        "inspector? Think about the end-game bonuses and which goods to collect, when to take "
        "risks, and how you want the other players to see you over the game.",
        keep="game",
    ),
    "revise_plan": ThinkStep(
        "Round 2 starts. Looking at what has happened so far, update your strategy for the rest "
        "of the game.",
        keep="game",
    ),
    "assess_leader": ThinkStep(
        "Who is most likely leading the game right now, and by how much? Bags let through stay "
        "secret, so estimate from coins, bag sizes, declarations, offers and what was inspected."
    ),
    "market_plan": ThinkStep(
        "Market: which goods are you focusing on (for the bonuses for most and second most), "
        "which cards do you discard, and do you take any cards from the top of the discard pile?"
    ),
    "pack_plan": ThinkStep(
        "Plan this turn with your hand: what you pack, which legal good you declare (everyone "
        "knows how many cards of each good the deck has, and all traders declare at the same "
        "time), whether and how much to offer the inspector or to wait, the worth and penalty "
        "at stake, what the inspector will think of you, and how you will answer if the "
        "inspector touches your bag, asks or names a price. Smuggle now, or keep cards for later? "
        "Given your standing and the turns left, how much risk should you take?"
    ),
    "inspect_plan": ThinkStep(
        "You are the inspector this turn. From the history and the patterns so far, whom should "
        "you watch, and how many coins can you afford to lose on opening honest bags?"
    ),
    "read_bags": ThinkStep(
        "The declarations and opening offers are in. For each trader, how likely is the bag a lie? "
        "Weigh the bag size, the declared good against the deck's card counts, any offer, the "
        "history and who is leading. Then decide the smallest bribe you would accept, or that you "
        "must inspect. End with one line per trader: NAME: lie N%, accept from M coins (or: must "
        "inspect)."
    ),
}


class CheckpointThinker(ThinkingLLMAgent):
    STEPS = STEPS

    def due_steps(self, data: dict[str, Any]) -> list[str]:
        due = []
        if not self.has_plan("game_plan"):
            due.append("game_plan")
        if data["turn"] >= len(data["coins"]) and not self.has_plan("revise_plan"):
            due.append("revise_plan")
        if data["role"] == "trader":
            if data["stage"] == "market" and not self.has_plan("market_plan"):
                due += ["assess_leader", "market_plan"]
            if data["stage"] == "pack" and not self.has_plan("pack_plan"):
                due.append("pack_plan")
        elif not self.has_plan("read_bags"):
            due += ["assess_leader", "inspect_plan", "read_bags"]
        return due
