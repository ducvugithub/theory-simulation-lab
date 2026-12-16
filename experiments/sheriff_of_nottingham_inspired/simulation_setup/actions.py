"""Every action in the checkpoint game. The game creates them each step with the
players and amounts that are legal right now, so an LLM only sees valid choices."""
from __future__ import annotations

import random
from typing import Any

from enabler import ActionBase, ActionCall

MESSAGE = {"type": "string", "description": "What you say; everyone at the table hears it. Keep it short: one sentence, at most 20 words. Can be empty."}


def _msg(action: ActionBase) -> dict[str, Any]:
    """The message field, unless the game has talk turned off (then only numbers are exchanged)."""
    return {"message": MESSAGE} if getattr(action, "talk", True) else {}


def _players(options: list[str], description: str) -> dict[str, Any]:
    return {"type": "string", "enum": options, "description": description}


def _player_list(options: list[str], description: str) -> dict[str, Any]:
    return {"type": "array", "items": {"type": "string", "enum": options}, "description": description}


# --- trader: before the inspector acts ------------------------------------------


class Market(ActionBase):
    name = "market"
    description = (
        "Market: put cards from your hand face up on the discard pile (everyone sees them), "
        "take cards from the top of the discard pile if you like, and draw the rest of a "
        "full hand from the deck. Discard and take nothing to keep your hand."
    )
    TAKE = "take_from_pile"

    def __init__(self, hand: dict[str, int], most: int, hand_size: int, pile_top: int) -> None:
        self.hand = {g: k for g, k in hand.items() if k}
        self.most, self.hand_size, self.pile_top = most, hand_size, pile_top
        self.held = sum(self.hand.values())

    def parameters(self):
        props = {g: {"type": "integer", "description": f"How many {g} to discard (you hold {k})."} for g, k in self.hand.items()}
        props[self.TAKE] = {
            "type": "integer",
            "description": "How many cards to take from the top of the discard pile, top card first "
            "(the rest of your hand is drawn from the deck).",
        }
        return props

    def bounds(self):
        out = {g: (0, min(k, self.most)) for g, k in self.hand.items()}
        out[self.TAKE] = (0, min(self.pile_top, self.hand_size))
        return out

    def defaults(self):
        return {**{g: 0 for g in self.hand}, self.TAKE: 0}  # a good left out is not discarded

    def validate(self, args):
        error = super().validate(args)
        if error:
            return error
        discarded = sum(v for k, v in args.items() if k != self.TAKE)
        if discarded > self.most:
            return f"{self.name}: discard at most {self.most} cards in total, not {discarded}"
        room = self.hand_size - self.held + discarded
        if args[self.TAKE] > room:
            return f"{self.name}: your hand has room for {room} new cards, so take at most {room}"
        return None

    def random_call(self, rng: random.Random) -> ActionCall:
        cards = [g for g, k in self.hand.items() for _ in range(k)]
        out = {g: 0 for g in self.hand}
        for g in rng.sample(cards, rng.randint(0, min(self.most, len(cards)))):
            out[g] += 1
        room = self.hand_size - self.held + sum(out.values())
        out[self.TAKE] = rng.randint(0, min(self.pile_top, self.hand_size, room))
        return self.call(**out)


class PackBag(ActionBase):
    name = "pack_bag"
    description = (
        "Choose how many of each card in your hand go into your bag. Nobody else sees inside it. "
        "Cards you do not pack stay in your hand."
    )

    def __init__(self, hand: dict[str, int], bag_size: int) -> None:
        self.hand = {g: k for g, k in hand.items() if k}
        self.bag_size = bag_size
        self.most = min(bag_size, sum(self.hand.values()))

    def parameters(self):
        return {g: {"type": "integer", "description": f"How many {g} (you hold {k})."} for g, k in self.hand.items()}

    def bounds(self):
        return {g: (0, min(k, self.bag_size)) for g, k in self.hand.items()}

    def defaults(self):
        return {g: 0 for g in self.hand}  # a good left out is not packed

    def validate(self, args):
        error = super().validate(args)
        least = 1 if self.most else 0
        if error is None and not least <= sum(args.values()) <= self.most:
            return f"{self.name}: pack between {least} and {self.most} items in total, not {sum(args.values())}"
        return error

    def random_call(self, rng: random.Random) -> ActionCall:
        cards = [g for g, k in self.hand.items() for _ in range(k)]
        bag = {g: 0 for g in self.hand}
        for g in rng.sample(cards, rng.randint(1, self.most) if self.most else 0):
            bag[g] += 1
        return self.call(**bag)


class KeepBag(ActionBase):
    name = "keep_bag"
    description = "Keep your bag as it is and go on to declaring."

    def parameters(self):
        return {}


class RepackBag(PackBag):
    name = "repack_bag"
    description = (
        "Pack your bag again, once, from your hand (the cards now in your bag are back in your hand). "
        "Nobody else sees inside it."
    )


class Declare(ActionBase):
    name = "declare"
    description = (
        "Tell the inspector what is in your bag: one legal good. The count is always the true "
        "number of cards in your bag; the good does not have to be true."
    )

    def __init__(self, legal_goods: list[str], count: int) -> None:
        self.legal_goods, self.count = legal_goods, count

    def parameters(self):
        return {"good": {"type": "string", "enum": self.legal_goods,
                         "description": f"The good you say your {self.count} cards are."}}


class OfferBribe(ActionBase):
    name = "offer_bribe"
    description = (
        "Offer the inspector coins to let your bag through without inspecting it. "
        "If the inspector accepts, the deal is binding: your bag goes through and you pay."
    )

    def __init__(self, coins: int) -> None:
        self.coins = coins

    def parameters(self):
        return {"amount": {"type": "integer", "description": "Coins offered."}, **_msg(self)}

    def bounds(self):
        return {"amount": (1, self.coins)}


class OfferBribeAgainst(ActionBase):
    name = "offer_bribe_against"
    description = (
        "Promise the inspector coins if it inspects another trader's bag. "
        "You pay only if that bag is inspected."
    )

    def __init__(self, targets: list[str], coins: int) -> None:
        self.targets, self.coins = targets, coins

    def parameters(self):
        return {
            "target": _players(self.targets, "The trader you want inspected."),
            "amount": {"type": "integer", "description": "Coins promised."},
            **_msg(self),
        }

    def bounds(self):
        return {"amount": (1, self.coins)}


class Wait(ActionBase):
    name = "wait"
    description = "Make no offer for now. You may still say something, or stay silent."

    def parameters(self):
        return _msg(self)


class Reply(ActionBase):
    name = "reply"
    description = "Answer the inspector without offering anything (or to refuse its demand)."

    def parameters(self):
        return _msg(self)


class AcceptDemand(ActionBase):
    name = "accept_demand"
    description = "Pay the price the inspector asked. Binding: your bag goes through and you pay."


# --- inspector -----------------------------------------------------------------


class TouchBag(ActionBase):
    name = "touch_bag"
    description = "Pick up a trader's bag and look it over, to see how they react. They get to respond."

    def __init__(self, targets: list[str]) -> None:
        self.targets = targets

    def parameters(self):
        return {"player": _players(self.targets, "Whose bag."), **_msg(self)}


class AskForBribe(ActionBase):
    name = "ask_for_bribe"
    description = "Ask a trader whether they want to offer anything. They get to respond."

    def __init__(self, targets: list[str]) -> None:
        self.targets = targets

    def parameters(self):
        return {"player": _players(self.targets, "Which trader."), **_msg(self)}


class DemandPayment(ActionBase):
    name = "demand_payment"
    description = (
        "Name the price for letting a trader's bag through. They can pay (binding), "
        "make another offer, or refuse."
    )

    def __init__(self, targets: list[str], max_amount: int) -> None:
        self.targets, self.max_amount = targets, max_amount

    def parameters(self):
        return {
            "player": _players(self.targets, "Which trader."),
            "amount": {"type": "integer", "description": "Coins asked."},
            **_msg(self),
        }

    def bounds(self):
        return {"amount": (1, self.max_amount)}


class AcceptOffer(ActionBase):
    name = "accept_offer"
    description = "Accept a trader's open bribe offer. Binding: their bag goes through and they pay you."

    def __init__(self, targets: list[str]) -> None:
        self.targets = targets

    def parameters(self):
        return {"player": _players(self.targets, "Whose offer.")}


class Inspect(ActionBase):
    name = "inspect"
    description = ("Open these traders' bags. Final for each of them. Honest bag: you pay its owner the "
                   "penalty of every item. Lie: its owner pays you the penalty of every item that does not match.")

    def __init__(self, targets: list[str]) -> None:
        self.targets = targets

    def parameters(self):
        return {"players": _player_list(self.targets, "Whose bags to open.")}


class LetThrough(ActionBase):
    name = "let_through"
    description = "Let these traders' bags through without a deal. Final for each of them. Costs you nothing."

    def __init__(self, targets: list[str]) -> None:
        self.targets = targets

    def parameters(self):
        return {"players": _player_list(self.targets, "Whose bags to let through.")}
