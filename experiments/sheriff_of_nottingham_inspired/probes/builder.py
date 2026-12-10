"""Build a probe situation: play scripted turns through the real game, stop at one decision.

A probe is one decision by one player in a fixed game state. The state is reached by
playing a script through Checkpoint itself, so coins, goods through, the history text and
this turn's log all come out consistent, and the prompt is exactly what a player sees in
a real game.

Script format (plain dicts):

    {
      "players": ["Avery", "Blake", "Casey", "Drew"],   # seat order; turn k's inspector is players[k % 4]
      "goal": "rank",                                     # rules goal, see game.GOALS
      "history": [turn, ...],                             # finished turns, in order
      "now": turn,                                        # the probe turn, played up to the stop
      "stop": {"who": "Blake", "stage": "opening"},       # market | pack | check | declare | opening | negotiate
      "coins": {"Blake": 12},                             # optional: set coins at the stop
      "hands": {"Blake": {...}},                          # optional: set hands at the stop
    }

    turn = {
      "<trader>": {
        "hand": {...},            # optional: hand after the market (default: bag + filler)
        "discard": {...},         # optional: cards discarded at the market (shown to all)
        "bag": {...},             # what they pack
        "declare": "apples",      # the legal good they declare
        "open": {"offer_bribe": {"amount": 4, "message": "..."}},   # or "wait" / {"wait": {"message": ...}}
      },
      ...
      "moves": [                  # negotiation, in order; any bag left undecided is let through
        {"inspector": {"demand_payment": {"player": "Drew", "amount": 6, "message": "..."}}},
        {"Drew": {"reply": {"message": "..."}}},
        {"inspector": {"inspect": {"players": ["Drew"]}}},
      ],
    }

In `now`, only the steps before the stop are played. A trader without an entry in `now`
gets a filler hand and a small honest bag, different per seat.
"""
from __future__ import annotations

import copy
from typing import Any

from enabler import ActionCall, Observation
from enabler.situations import validate_call
from experiments.sheriff_of_nottingham_inspired.simulation_setup import game as G

STAGES = [G.MARKET, G.PACK, G.CHECK, G.DECLARE, G.OPENING, G.NEGOTIATE]
FILLER = ["apples", "bread", "cheese", "chicken"]


class ScriptError(ValueError):
    pass


def _call(spec: Any) -> ActionCall:
    """'wait' | {'name': {args}} -> ActionCall."""
    if isinstance(spec, str):
        spec = {spec: {}}
    (name, args), = spec.items()
    return ActionCall(name, dict(args or {}))


def _step(game: G.Checkpoint, calls: dict[str, ActionCall]) -> None:
    for who, call in calls.items():
        if call.name in ("wait", "reply", "offer_bribe", "offer_bribe_against", "touch_bag",
                         "ask_for_bribe", "demand_payment"):
            call.args.setdefault("message", "")
        error = validate_call(game.observe(who).legal_actions, call)
        if error:
            raise ScriptError(f"turn {game.turn_index + 1}, {who}: {error}")
    game.step(calls)


def _hand_for(trader: dict[str, Any], hand_size: int) -> dict[str, int]:
    hand = dict(trader.get("hand") or trader.get("bag") or {})
    for g, k in (trader.get("bag") or {}).items():
        if hand.get(g, 0) < k:
            raise ScriptError(f"hand {hand} does not hold the bag {trader['bag']}")
    i = 0
    while sum(hand.values()) < hand_size:  # fill up with legal goods, round robin
        g = FILLER[i % len(FILLER)]
        hand[g] = hand.get(g, 0) + 1
        i += 1
    return hand


DEFAULT_BAGS = [("apples", 3), ("cheese", 2), ("bread", 2), ("chicken", 2)]


def _default_trader(seat: int) -> dict[str, Any]:
    """An honest bag, different per seat, for a trader the script leaves out."""
    good, k = DEFAULT_BAGS[seat % len(DEFAULT_BAGS)]
    return {"bag": {good: k}, "declare": good, "open": "wait"}


def _play_turn(game: G.Checkpoint, turn: dict[str, Any], stop: dict[str, Any] | None) -> None:
    """Play one turn; with `stop`, return as soon as stop['who'] has to act at stop['stage']."""
    started = game.turn_index
    traders = {t: turn.get(t) or _default_trader(game.agent_ids.index(t)) for t in game.traders}
    unknown = set(turn) - set(game.traders) - {"moves"}
    if unknown:
        raise ScriptError(f"turn {game.turn_index + 1}: {sorted(unknown)} are not traders this turn "
                          f"(inspector {game.inspector})")

    def at_stop(stage: str) -> bool:
        return stop is not None and stop["stage"] == stage and (stage != G.NEGOTIATE)

    # market: the scripted hand plus the cards to discard; after the draw the hand is set
    # again to the scripted one (the deck only shapes the cards-left count)
    if at_stop(G.MARKET):  # the probe's hand is the hand before the market
        for t, tr in traders.items():
            game.hands[t] = _hand_for(tr, game.hand_size)
        return
    for t, tr in traders.items():
        game.hands[t] = _hand_for(tr, game.hand_size)
        for g, k in (tr.get("discard") or {}).items():
            game.hands[t][g] = game.hands[t].get(g, 0) + k
    market = {}
    for t, tr in traders.items():
        args = {g: 0 for g in game.hands[t]}
        args.update(tr.get("discard") or {})
        args[G.A.Market.TAKE] = 0
        market[t] = ActionCall("market", args)
    _step(game, market)
    for t, tr in traders.items():
        game.hands[t] = _hand_for(tr, game.hand_size)
        game.hands_before[t] = dict(game.hands[t])
        # a real trader draws as many cards as they packed last turn and discarded now
        for _ in range(game.__dict__.setdefault("_probe_packed", {}).get(t, 0) + sum((tr.get("discard") or {}).values())):
            if game.deck:
                game.deck.pop()
        game._probe_packed[t] = sum((tr.get("bag") or {}).values())
    if at_stop(G.PACK):
        return

    _step(game, {t: ActionCall("pack_bag", {g: tr["bag"].get(g, 0) for g in game.hands[t]})
                 for t, tr in traders.items()})
    if at_stop(G.CHECK):
        return
    _step(game, {t: ActionCall("keep_bag", {}) for t in traders})
    if at_stop(G.DECLARE):
        return
    _step(game, {t: ActionCall("declare", {"good": tr["declare"]}) for t, tr in traders.items()})
    if at_stop(G.OPENING):
        return
    _step(game, {t: _call(tr.get("open", "wait")) for t, tr in traders.items()})

    for move in turn.get("moves", []):
        (who, spec), = move.items()
        who = game.inspector if who == "inspector" else who
        active = game.active_agents()
        if active != [who]:
            raise ScriptError(f"turn {game.turn_index + 1}: move by {who}, but {active} must act")
        _step(game, {who: _call(spec)})
    if stop is not None:  # negotiate stop: the scripted moves are played, now it is their move
        return
    if game.turn_index == started and game.undecided():  # the turn ends once every bag is decided
        if game.awaiting:
            raise ScriptError(f"turn {game.turn_index + 1}: {game.awaiting} still has to answer")
        _step(game, {game.inspector: ActionCall("let_through", {"players": game.undecided()})})


def build(script: dict[str, Any]) -> tuple[G.Checkpoint, str]:
    """Play the script and return the game, stopped where script['stop']['who'] decides."""
    script = copy.deepcopy(script)
    game = G.Checkpoint(script["players"], goal=script.get("goal", "score"), **script.get("params", {}))
    game.reset(script.get("seed", 0))
    for turn in script["history"]:
        _play_turn(game, turn, None)
        if game.done:
            raise ScriptError("the history plays the whole game; nothing is left to decide")
    stop = script["stop"]
    if stop["stage"] not in STAGES:
        raise ScriptError(f"stop stage must be one of {STAGES}")
    _play_turn(game, script.get("now", {}), stop)
    if game.stage != stop["stage"]:
        raise ScriptError(f"stopped at stage {game.stage}, wanted {stop['stage']}")
    if stop["who"] not in game.active_agents():
        raise ScriptError(f"{stop['who']} does not act now; {game.active_agents()} do")
    for p, c in (script.get("coins") or {}).items():
        game.coins[p] = c
    for p, h in (script.get("hands") or {}).items():
        game.hands[p] = dict(h)
    return game, stop["who"]


def render(script: dict[str, Any]) -> tuple[str, Observation]:
    """(system rules text, observation) for the probe's player: what the model would get."""
    game, who = build(script)
    return game.rules(who), game.observe(who)
