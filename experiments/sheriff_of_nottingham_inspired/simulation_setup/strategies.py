"""One configurable rule-based player for both roles, so tables can mix rules and LLMs.

Trader params:
  lie_rate        chance of smuggling this turn, if the hand holds contraband (else an
                  honest bag of the legal good it holds most of; with no legal good in
                  hand it has to lie)
  smuggle_items   how many contraband cards a smuggling bag hides among legal ones
  max_bribe       most it pays to get through: pays a demand up to this, else offers it
  opening_bribe   when smuggling, offer the bribe before the inspector says anything
  bribe_tiers     optional: bribe a share of what is at stake (worth + penalty of the
                  hidden goods) instead of a fixed max_bribe. A list of
                  [stake up to, lowest share, highest share]; the share is drawn once per
                  turn from the first tier the stake fits (last tier: null = no limit);
                  true uses DEFAULT_TIERS.
                  Pays a demand up to 1.5x its own bribe.
  pack_by_value   pick the legal good with the highest count x value (not just the most
                  cards); an honest player (lie_rate 0) also swaps away every other good
                  at the market, to collect that one
Inspector params:
  inspect_rate    chance of inspecting a bag without a deal
  inspect_by_size optional: chance of inspecting by declared count, a list for 1, 2, ...
                  goods (the last entry covers bigger bags); replaces inspect_rate
  accept_per_good accepts any offer of at least this many coins per declared good
                  (0: off; min_bribe still applies)
  min_bribe       accepts any offer of at least this (0: never accepts)
  demand          first asks every trader for this price (0: never asks)
"""
from __future__ import annotations

from typing import Any

# small (one card) / medium (two) / large lies: 15-20%, 25-35%, 45-50% of the stake
DEFAULT_TIERS = [[15, 0.15, 0.20], [30, 0.25, 0.35], [None, 0.45, 0.50]]

from enabler import ActionCall, AgentBase, Decision, Observation
from experiments.sheriff_of_nottingham_inspired.simulation_setup.goods import Catalogue


class RuleBased(AgentBase):
    def setup(self, rules: str, seed: str, notes: list[str] | None = None) -> None:
        super().setup(rules, seed, notes)
        self._plans: dict[int, tuple[dict[str, int], str, int]] = {}
        self._inspect: dict[tuple[int, str], bool] = {}
        self._bribes: dict[int, int] = {}

    def p(self, key: str, default: Any = 0) -> Any:
        return self.params.get(key, default)

    def act(self, obs: Observation) -> Decision:
        d = obs.data
        call = self._inspector(d) if d["role"] == "inspector" else self._trader(d)
        legal = {a.name: a for a in obs.legal_actions}
        if call.name in legal:  # drop the message where the game has talk turned off
            call.args = {k: v for k, v in call.args.items() if k in legal[call.name].parameters()}
        return Decision(call)

    def _target(self, cat: Catalogue, hand: dict[str, int], size: int) -> str | None:
        """The legal good this turn's bag is built on."""
        legal = [g for g in cat.legal if hand.get(g)]
        if not legal:
            return None
        if self.p("pack_by_value", False):
            return max(legal, key=lambda g: (min(hand[g], size) * cat.goods[g].value, cat.goods[g].value))
        return max(legal, key=lambda g: (hand[g], cat.goods[g].value))

    # --- trader ------------------------------------------------------------------

    def _plan(self, d: dict[str, Any]) -> tuple[dict[str, int], str, int]:
        """This turn's (bag, declared good, declared count), chosen once from the hand."""
        if d["turn"] in self._plans:
            return self._plans[d["turn"]]
        cat: Catalogue = d["catalogue"]
        hand, size = d["hand"], d["bag_size"]
        legal = [g for g in cat.legal if hand.get(g)]
        contra = sorted((g for g in cat.contraband if hand.get(g)), key=lambda g: -cat.goods[g].value)
        good = self._target(cat, hand, size) or cat.legal[0]
        bag: dict[str, int] = {}
        hidden = min(self.p("smuggle_items", 2), size - 1) if contra and self.rng.random() < self.p("lie_rate") else 0
        if not legal:  # nothing legal to declare: has to lie
            hidden = size
        for g in contra:
            take = min(hand[g], hidden - sum(bag.values()))
            if take > 0:
                bag[g] = take
        count = min(hand.get(good, 0), size - sum(bag.values()))
        if count:
            bag[good] = count
        declared = sum(bag.values())  # the declared count is always the number of cards
        self._plans[d["turn"]] = (bag, good, declared)
        return self._plans[d["turn"]]

    def _bribe(self, d: dict[str, Any], bag: dict[str, int], good: str, count: int) -> int:
        """What it will pay this turn: max_bribe, or a share of the stake with bribe_tiers."""
        tiers = self.p("bribe_tiers", None)
        tiers = DEFAULT_TIERS if tiers is True else tiers
        if not tiers:
            return min(self.p("max_bribe"), d["coins"][d["me"]])
        if d["turn"] not in self._bribes:
            cat: Catalogue = d["catalogue"]
            hidden = dict(bag)
            hidden[good] = max(0, hidden.get(good, 0) - count)  # declared cards get through anyway
            stake = cat.value(hidden) + cat.penalty(hidden)
            _, low, high = next(t for t in tiers if t[0] is None or stake <= t[0])
            self._bribes[d["turn"]] = max(1, round(stake * self.rng.uniform(low, high))) if stake else 0
        return min(self._bribes[d["turn"]], d["coins"][d["me"]])

    def _trader(self, d: dict[str, Any]) -> ActionCall:
        if d["stage"] == "market":  # a player who never smuggles swaps its contraband away
            out = {g: 0 for g in d["hand"] if d["hand"][g]}
            if not self.p("lie_rate"):
                cat: Catalogue = d["catalogue"]
                drop = list(cat.contraband)
                if self.p("pack_by_value", False):
                    keep = self._target(cat, d["hand"], d["bag_size"])
                    drop += sorted((g for g in cat.legal if g != keep), key=lambda g: cat.goods[g].value)
                for g in drop:
                    if g in out:
                        out[g] = min(d["hand"][g], 5 - sum(out.values()))
            return ActionCall("market", {**out, "take_from_pile": 0})
        bag, good, count = self._plan(d)
        hidden = bag != {good: count}
        bribe = self._bribe(d, bag, good, count) if hidden else 0
        willing = int(bribe * 1.5) if self.p("bribe_tiers", None) else bribe

        if d["stage"] == "pack":
            return ActionCall("pack_bag", {g: bag.get(g, 0) for g in d["hand"] if d["hand"][g]})
        if d["stage"] == "check":
            return ActionCall("keep_bag", {})
        if d["stage"] == "declare":
            return ActionCall("declare", {"good": good})
        if d["stage"] == "opening":
            if hidden and self.p("opening_bribe", False) and bribe >= 1:
                return ActionCall("offer_bribe", {"amount": bribe, "message": "For your trouble."})
            return ActionCall("wait", {"message": ""})
        demand = d["demands"].get(d["me"])
        if demand is not None and hidden and demand <= willing:
            return ActionCall("accept_demand")
        if hidden and bribe >= 1 and d["offers"].get(d["me"]) != bribe:
            return ActionCall("offer_bribe", {"amount": bribe, "message": "Let's keep this simple."})
        return ActionCall("reply", {"message": "Only what I declared. Check it if you like."})

    # --- inspector ---------------------------------------------------------------

    def _inspector(self, d: dict[str, Any]) -> ActionCall:
        undecided, offers = d["undecided"], d["offers"]
        min_bribe, demand, per_good = self.p("min_bribe"), self.p("demand"), self.p("accept_per_good")
        for t in undecided:
            offer = offers.get(t, 0)
            if offer and ((min_bribe and offer >= min_bribe) or (per_good and offer >= per_good * d["declarations"][t][1])):
                return ActionCall("accept_offer", {"player": t})
        for t in undecided:
            if demand and d["exchanges"][t] == 0:
                return ActionCall("demand_payment", {"player": t, "amount": demand, "message": "Pay up or I open it."})
        for t in undecided:
            key = (d["turn"], t)
            if key not in self._inspect:
                by_size = self.p("inspect_by_size", None)
                if by_size:
                    rate = by_size[min(d["declarations"][t][1], len(by_size)) - 1]
                else:
                    rate = self.p("inspect_rate")
                self._inspect[key] = self.rng.random() < rate
        to_inspect = [t for t in undecided if self._inspect[(d["turn"], t)]]
        if to_inspect:
            return ActionCall("inspect", {"players": to_inspect})
        return ActionCall("let_through", {"players": undecided})
