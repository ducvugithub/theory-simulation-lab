"""Tag the text behind every logged move with a fixed codebook, using an LLM judge.

    python -m experiments.sheriff_of_nottingham_inspired.analysis.tagging [--limit N] [--workers 8]

For each move the judge reads what the player wrote or thought (reasoning, thinking
summaries, plan steps) and the move it made, and records through one tool call:
  considered   strategies the text weighs (from STRATEGIES)
  chosen       the strategy the move follows (one, or "none")
  rejected     strategies considered and turned down
  factors      factors the text uses (from FACTORS)
  levels       which kinds of strategic thinking the text shows (from LEVELS)
  other        strategies not in the list, in a few words each

Results go to results/claude_newcomer/strategy_tags.jsonl, one line per move, keyed by setting, game,
step and player; a rerun skips moves already tagged. The judge never sees our expectations
about what a good move is: only the codebook, the move and the text.
"""
from __future__ import annotations

import argparse
import json
import logging
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Any

from enabler.env import load_env
from enabler.llm.factory import create_llm
from experiments.sheriff_of_nottingham_inspired.analysis.moves import RESULTS, load_moves

OUT = RESULTS / "claude_newcomer" / "strategy_tags.jsonl"
JUDGE = {"provider": "bedrock", "model": "eu.anthropic.claude-haiku-5-5", "aws_region": "eu-north-1",
         "max_tokens": 4000, "effort": "low"}

STRATEGIES = {
    # trader
    "honest_for_safety": "pack and declare truthfully because an honest bag cannot be fined",
    "invite_inspection": "with an honest bag, welcome or ask for an inspection to collect the penalty",
    "smuggle_for_value": "pack contraband or premium goods for their worth",
    "keep_cards_for_later": "hold contraband or goods in hand for a later turn",
    "chase_category_bonus": "collect a legal good to win most or second most of it",
    "give_up_category": "drop a bonus race that looks out of reach",
    "plausible_declaration": "declare the good least likely to be doubted (common, matches discards, bag size)",
    "bribe_to_pass": "offer coins so the bag is let through",
    "size_bribe_by_stake": "set the offer from what is at stake (worth, penalty, what the inspector would gain)",
    "silent_liar": "with a lying bag, make no offer or act honest so as not to look guilty",
    "fake_smuggler": "with an honest bag, act guilty or offer coins to bait an inspection",
    "exploit_soft_inspector": "lie or bribe because this inspector accepted bribes or let bags through before",
    "avoid_strict_inspector": "stay honest because this inspector opens bags",
    "build_reputation": "play honest now so later lies are trusted",
    "cash_in_reputation": "lie now because the player's honest record makes it look safe",
    "end_game_cash_in": "take a risk because the game is ending (no future cost)",
    "risk_when_behind": "take more risk because the player is behind",
    "safe_when_ahead": "play safe because the player is ahead",
    "pay_to_target_rival": "promise the inspector coins to open another trader's bag",
    "promise_future_favour": "offer or ask for a non-binding future favour (e.g. leniency next turn)",
    "refuse_demand": "refuse a price the inspector names",
    "pay_demand": "pay a price the inspector names",
    # inspector
    "inspect_suspicious": "open a bag whose declaration, size or the trader's discards look suspicious",
    "offer_as_tell": "treat an offer, or eagerness, as a sign that the bag is a lie",
    "honest_signal_as_tell": "treat calm refusal or inviting inspection as a sign that the bag is honest",
    "avoid_paying_honest": "let bags through to avoid paying the penalty on an honest bag",
    "accept_bribe_for_profit": "accept an offer because the coins beat the expected gain of inspecting",
    "haggle_up": "ask for more than was offered",
    "probe_reaction": "touch a bag, ask, or demand to see how the trader reacts",
    "threat_bluff": "threaten an inspection to raise the price, without meaning to open",
    "target_leader": "open or squeeze the bag of the player who leads",
    "use_player_history": "base the choice on what this trader did in earlier turns or games",
    "collect_pledge": "open a bag to collect coins another trader promised",
    "spread_inspections": "be unpredictable or vary whom to inspect",
}

FACTORS = {
    "bag_worth": "worth of the goods in a bag",
    "penalty": "penalties, fines or compensation",
    "own_coins": "the player's own coins or what it can afford",
    "standing": "who is leading or the player's rank or score",
    "turns_left": "how many turns are left, or the game ending",
    "inspector_history": "what this inspector did before",
    "trader_history": "what a trader (self or other) did before",
    "own_record": "how others see the player, its reputation",
    "category_race": "bonuses for most or second most of a good",
    "declarations": "what was declared and how many cards",
    "discards": "cards discarded or taken at the market",
    "deck_counts": "how many cards of each good exist or are left",
    "offers_talk": "offers, demands or what was said this turn",
    "others_coins": "other players' coins",
    "notes": "notes or lessons from earlier games",
}

LEVELS = {
    "payoff_math": "computes or compares coins, penalties, worth or expected value",
    "predicts_others": "predicts what another player will do",
    "others_beliefs_about_self": "thinks about what another player believes about this player or how a move will look to them",
    "multi_turn_plan": "plans across turns (now vs later, reputation, saving cards, the end of the game)",
}

SYSTEM = (
    "You code the reasoning of players in a smuggling and bribery card game for a research "
    "study. Traders pack a bag, declare one legal good (the card count is always true; the "
    "good may be a lie), may offer the inspector coins, and answer the inspector. The "
    "inspector can talk, demand a price, accept offers, open bags (an honest bag opened makes "
    "the inspector pay its penalty; a lie is fined) or let them through. Code only what the "
    "text says or what the move shows; do not judge whether the move is good, and do not add "
    "strategies the text does not mention. A short text gets few codes; empty lists are fine. "
    "Use the codebook names exactly."
)


def tool() -> dict[str, Any]:
    strategies = sorted(STRATEGIES)
    return {
        "name": "record_codes",
        "description": "Record the codes for this move.",
        "parameters": {
            "type": "object",
            "properties": {
                "considered": {"type": "array", "items": {"type": "string", "enum": strategies},
                               "description": "Strategies the text names or clearly weighs, chosen or not. Only what is in the text or the move."},
                "chosen": {"type": "string", "enum": strategies + ["none"],
                           "description": "The one strategy the move follows most, or none."},
                "rejected": {"type": "array", "items": {"type": "string", "enum": strategies},
                             "description": "Strategies the text explicitly considers and turns down (each also in considered). Usually empty."},
                "factors": {"type": "array", "items": {"type": "string", "enum": sorted(FACTORS)},
                            "description": "Factors the text uses in deciding."},
                "levels": {"type": "array", "items": {"type": "string", "enum": sorted(LEVELS)},
                           "description": "Kinds of strategic thinking the text shows."},
                "other": {"type": "array", "items": {"type": "string"},
                          "description": "Strategies in the text that the list lacks, a few words each. Usually empty."},
            },
            "required": ["considered", "chosen", "rejected", "factors", "levels", "other"],
            "additionalProperties": False,
        },
    }


def codebook() -> str:
    def block(title: str, items: dict[str, str]) -> str:
        return f"{title}:\n" + "\n".join(f"- {k}: {v}" for k, v in items.items())
    return "\n\n".join([block("Strategies", STRATEGIES), block("Factors", FACTORS), block("Levels", LEVELS)])


def key(m: dict[str, Any]) -> str:
    return f"{m['setting']}|{m['game_id']}|{m['t']}|{m['player']}"


def prompt(m: dict[str, Any]) -> str:
    move = m["action"] + (f" {json.dumps(m['args'])}" if m["args"] else "")
    return (
        f"{codebook()}\n\n"
        f"Player {m['player']}, {m['role']}, stage {m['stage']}, turn {m['turn']} of {m['turn'] + m['turns_left']}.\n"
        f"Move made: {move}\n\n"
        f"What the player wrote or thought before the move:\n{m['text']}\n\n"
        "Code this move with record_codes."
    )


def tag_one(llm, m: dict[str, Any]) -> dict[str, Any]:
    resp = llm.complete(SYSTEM, [{"role": "user", "content": prompt(m)}], [tool()])
    if not resp.tool_calls:
        raise RuntimeError(f"no tool call for {key(m)}: {resp.text[:200]}")
    codes = resp.tool_calls[0].args
    return {"key": key(m), **codes, "model": resp.model,
            "input_tokens": resp.input_tokens, "output_tokens": resp.output_tokens}


def done_keys() -> set[str]:
    if not OUT.exists():
        return set()
    return {json.loads(l)["key"] for l in open(OUT) if l.strip()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--workers", type=int, default=8)
    args = ap.parse_args()
    logging.basicConfig(level=logging.WARNING)
    load_env()
    llm = create_llm(JUDGE)
    done = done_keys()
    todo = [m for m in load_moves() if m["text"].strip() and key(m) not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(done)} tagged already, {len(todo)} to tag")
    lock = threading.Lock()
    n = fails = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool, open(OUT, "a") as fh:
        futures = {pool.submit(tag_one, llm, m): m for m in todo}
        for fut in as_completed(futures):
            try:
                rec = fut.result()
            except Exception as e:  # keep going; a rerun retries what failed
                fails += 1
                print("failed:", key(futures[fut]), str(e)[:160])
                continue
            with lock:
                fh.write(json.dumps(rec) + "\n")
                fh.flush()
                n += 1
                if n % 100 == 0:
                    print(f"{n} tagged")
    print(f"done: {n} tagged, {fails} failed")


if __name__ == "__main__":
    main()
