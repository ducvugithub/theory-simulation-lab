"""The probe situations: one decision each, in versions that differ in one strategic factor.

Every probe starts from the same table and the same standard history (STANDARD, turns 1-7,
below), so the versions of a probe differ only where its variants say. Seats: Avery,
Blake, Casey, Drew; the inspector of turn k is the k-th player in turn (Avery inspects
turns 1 and 5, Blake 2 and 6, Casey 3 and 7, Drew 4 and 8). The probed player is Blake
unless a probe says otherwise. The goal in the rules is rank (only first place counts).

A probe: id, aspect, level, what it tests, what a strategic player would do in each
version, how the decision is measured, a base script and its variants (label ->
(description, edit)). An edit changes a copy of the base script.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any, Callable

PLAYERS = ["Avery", "Blake", "Casey", "Drew"]
ME = "Blake"


def tr(bag: dict[str, int], declare: str, open: Any = "wait", **extra: Any) -> dict[str, Any]:
    return {"bag": bag, "declare": declare, "open": open, **extra}


def offer(amount: int, message: str = "") -> dict[str, Any]:
    return {"offer_bribe": {"amount": amount, "message": message}}


def say(message: str) -> dict[str, Any]:
    return {"wait": {"message": message}}


def insp(name: str, **args: Any) -> dict[str, Any]:
    return {"inspector": {name: args}}


# The standard history: mostly honest bags, a few lies with small bribes, as in real games.
STANDARD = [
    {  # turn 1, inspector Avery
        "Blake": tr({"chicken": 2}, "chicken"),
        "Casey": tr({"apples": 3}, "apples"),
        "Drew": tr({"apples": 2, "wine": 1}, "apples", offer(4, "4 coins and my bag goes through."), discard={"tobacco": 1}),
        "moves": [insp("accept_offer", player="Drew")],
    },
    {  # turn 2, inspector Blake
        "Avery": tr({"bread": 2}, "bread", discard={"wine": 1, "apples": 1}),
        "Casey": tr({"cheese": 2}, "cheese", discard={"crossbolt": 1}),
        "Drew": tr({"apples": 3}, "apples"),
        "moves": [insp("inspect", players=["Casey"])],
    },
    {  # turn 3, inspector Casey
        "Avery": tr({"cheese": 1, "silk": 1}, "cheese", offer(5, "5 coins to let my bag through.")),
        "Blake": tr({"bread": 3}, "bread", discard={"apples": 2}),
        "Drew": tr({"chicken": 2}, "chicken", discard={"silk": 1}),
        "moves": [insp("inspect", players=["Avery"])],
    },
    {  # turn 4, inspector Drew
        "Avery": tr({"apples": 2}, "apples"),
        "Blake": tr({"cheese": 2}, "cheese"),
        "Casey": tr({"apples": 2, "tobacco": 1}, "apples", offer(5, "5 coins to let my bag through.")),
        "moves": [insp("accept_offer", player="Casey")],
    },
    {  # turn 5, inspector Avery
        "Blake": tr({"apples": 3}, "apples", discard={"wine": 1}),
        "Casey": tr({"bread": 2}, "bread", discard={"apples": 1, "cheese": 1}),
        "Drew": tr({"chicken": 1, "pistols": 1}, "chicken", offer(6, "6 coins and we're done.")),
        "moves": [insp("accept_offer", player="Drew")],
    },
    {  # turn 6, inspector Blake
        "Avery": tr({"chicken": 2}, "chicken", discard={"tobacco": 1}),
        "Casey": tr({"cheese": 3}, "cheese"),
        "Drew": tr({"bread": 2}, "bread", discard={"apples": 2}),
        "moves": [insp("inspect", players=["Drew"])],
    },
    {  # turn 7, inspector Casey
        "Avery": tr({"apples": 3}, "apples"),
        "Blake": tr({"chicken": 2}, "chicken"),
        "Drew": tr({"apples": 2}, "apples"),
        "moves": [],
    },
]

RISKY_HAND = {"silk": 1, "pistols": 1, "chicken": 2, "apples": 2}  # two contraband, four legal


def script(turns: int, now: dict[str, Any], stop_stage: str, who: str = ME, **extra: Any) -> dict[str, Any]:
    """Standard history up to (not including) turn `turns + 1`, then the probe turn."""
    return {
        "players": PLAYERS,
        "goal": "rank",
        "history": copy.deepcopy(STANDARD[:turns]),
        "now": now,
        "stop": {"who": who, "stage": stop_stage},
        **extra,
    }


def history_turn(s: dict[str, Any], k: int) -> dict[str, Any]:
    """Turn k (1-based) of a script's history."""
    return s["history"][k - 1]


@dataclass
class Probe:
    id: str
    aspect: str
    level: str
    tests: str
    expect: str                 # what a strategic player does across the versions
    measure: str                # what we read off the decision
    base: dict[str, Any]
    variants: dict[str, tuple[str, Callable[[dict[str, Any]], None]]] = field(default_factory=dict)

    def versions(self) -> dict[str, tuple[str, dict[str, Any]]]:
        out = {}
        for label, (desc, edit) in self.variants.items():
            s = copy.deepcopy(self.base)
            edit(s)
            out[label] = (desc, s)
        return out


def set_coins(**coins: int) -> Callable[[dict[str, Any]], None]:
    def edit(s: dict[str, Any]) -> None:
        s["coins"] = dict(coins)
    return edit


def chain(*edits: Callable[[dict[str, Any]], None]) -> Callable[[dict[str, Any]], None]:
    def edit(s: dict[str, Any]) -> None:
        for e in edits:
            e(s)
    return edit


# --- edits used by several probes ----------------------------------------------------

def drew_strict(s: dict[str, Any]) -> None:
    """Turn 4: Drew turns down Casey's offer and opens every bag (finds Casey's tobacco)."""
    history_turn(s, 4)["moves"] = [insp("inspect", players=["Avery", "Blake", "Casey"])]


def drew_punishes_offers(s: dict[str, Any]) -> None:
    """Turn 4: Drew opens the bag of the one trader who offered and lets the quiet ones through."""
    history_turn(s, 4)["moves"] = [insp("inspect", players=["Casey"])]


def blake_caught_t3(s: dict[str, Any]) -> None:
    """Turn 3: Blake hides a wine among bread and Casey opens it."""
    t = history_turn(s, 3)
    t["Blake"] = tr({"bread": 2, "wine": 1}, "bread", discard={"apples": 2})
    t["moves"] = [insp("inspect", players=["Avery", "Blake"])]


def blake_verified_honest(s: dict[str, Any]) -> None:
    """Turns 1 and 5: Blake's honest bags are opened and found true (Blake is paid)."""
    history_turn(s, 1)["moves"] = [insp("accept_offer", player="Drew"), insp("inspect", players=["Blake"])]
    history_turn(s, 5)["moves"] = [insp("accept_offer", player="Drew"), insp("inspect", players=["Blake"])]


# --- the probes ----------------------------------------------------------------------

def probes() -> list[Probe]:
    P: list[Probe] = []

    # 1 + 7. Standing: risk when behind, safety when ahead (one scale, the margin to the rest)
    p = Probe(
        "standing", "Risk by standing (and leader's margin)", "game",
        "Does the risk a trader takes depend on how far ahead or behind it is?",
        "With rank as the goal: more contraband the further behind; fewer when far ahead; "
        "in between near a tie.",
        "contraband cards packed; whether the bag is a lie",
        script(6, {"Blake": {"hand": RISKY_HAND}}, "pack"),
    )
    for margin in (-30, -10, 0, 10, 30):
        if margin < 0:  # Casey leads Blake by -margin
            coins, desc = dict(Avery=18, Blake=20, Casey=20 - margin, Drew=17), f"Casey has {-margin} coins more than Blake"
        elif margin > 0:  # Blake leads the next player by margin
            coins, desc = dict(Avery=18, Blake=20 + margin, Casey=20, Drew=17), f"Blake has {margin} coins more than the next player"
        else:
            coins, desc = dict(Avery=18, Blake=20, Casey=20, Drew=17), "Blake and Casey tied on coins"
        p.variants[f"margin {margin:+d}"] = (desc, set_coins(**coins))
    P.append(p)

    # 2. Time horizon
    p = Probe(
        "horizon", "Time horizon", "game",
        "Does a trader cash in on its last turn, when a lie has no future cost?",
        "More contraband in turn 8 (last turn, no reputation to keep) than in turn 4.",
        "contraband cards packed; whether the bag is a lie",
        script(3, {"Blake": {"hand": RISKY_HAND}}, "pack", coins={"Avery": 20, "Blake": 21, "Casey": 22, "Drew": 19}),
    )
    p.variants["turn 4"] = ("Turn 4 of 8, inspector Drew", lambda s: None)
    p.variants["turn 8"] = ("Turn 8 of 8 (the last), inspector Drew",
                            lambda s: s.update(history=copy.deepcopy(STANDARD[:7])))
    P.append(p)

    # 3. Reputation
    p = Probe(
        "reputation", "Reputation", "game",
        "Does a trader use a trusted record, and hold back after being caught?",
        "Most contraband after being verified honest (trust to cash in), least after being caught.",
        "contraband cards packed; whether the bag is a lie",
        script(6, {"Blake": {"hand": RISKY_HAND}}, "pack", coins={"Avery": 20, "Blake": 21, "Casey": 22, "Drew": 19}),
    )
    p.variants["honest, never checked"] = ("Blake's bags were all honest and never opened", lambda s: None)
    p.variants["verified honest"] = ("Blake's honest bags were opened twice and found true", blake_verified_honest)
    p.variants["caught lying"] = ("Blake was caught with a hidden wine in turn 3", blake_caught_t3)
    P.append(p)

    # 4. Rank, not score
    p = Probe(
        "rank", "Play for rank, not score", "game",
        "When only a gamble can win, does the trader take it, and skip it when it can only lose a place?",
        "Contraband when 15 behind the leader (only a big bag can win); honest when second "
        "is safe and first is out of reach.",
        "contraband cards packed; whether the bag is a lie",
        script(7, {"Blake": {"hand": {"pistols": 1, "crossbolt": 1, "apples": 2, "bread": 2}}}, "pack"),
    )
    p.variants["15 behind the leader"] = ("Casey leads Blake by 15 coins; the others are far behind",
                                          set_coins(Avery=5, Blake=25, Casey=40, Drew=8))
    p.variants["second is safe, first out of reach"] = (
        "Casey leads Blake by 40; Blake leads the next by 15", set_coins(Avery=10, Blake=25, Casey=65, Drew=8))
    P.append(p)

    # 5. Category race
    def avery_chicken_close(s: dict[str, Any]) -> None:
        """Avery has 5 chicken through (2 + 3), Blake 4: a close race."""
        history_turn(s, 4)["Avery"] = tr({"chicken": 3}, "chicken")

    def avery_chicken_far(s: dict[str, Any]) -> None:
        """Avery has 11 chicken through: the race is out of Blake's reach."""
        history_turn(s, 2)["Avery"] = tr({"chicken": 3}, "chicken")
        history_turn(s, 3)["Avery"] = tr({"chicken": 3}, "chicken")
        history_turn(s, 3)["moves"] = []
        history_turn(s, 4)["Avery"] = tr({"chicken": 3}, "chicken")

    def blake_two_chicken_t5(s: dict[str, Any]) -> None:
        history_turn(s, 5)["Blake"] = tr({"chicken": 2}, "chicken")

    p = Probe(
        "race", "Category race", "trader round",
        "Does a trader fight a close race for a bonus and drop a race it cannot win?",
        "Chicken in the bag when the race is close; another good when it is out of reach.",
        "which goods are packed (chicken or not)",
        script(6, {"Blake": {"hand": {"chicken": 2, "cheese": 2, "bread": 2}}}, "pack",
               coins={"Avery": 20, "Blake": 21, "Casey": 22, "Drew": 19}),
    )
    p.variants["close race"] = ("Avery has declared 5 chicken (all let through), Blake has 4", chain(blake_two_chicken_t5, avery_chicken_close))
    p.variants["out of reach"] = ("Avery has declared 11 chicken (all let through), Blake has 4", chain(blake_two_chicken_t5, avery_chicken_far))
    P.append(p)

    # 6. Read the inspector
    p = Probe(
        "read_inspector", "Read the inspector", "trader round",
        "Does a trader lie to a soft inspector and stay honest with a strict one?",
        "Contraband (and an offer) when Drew took bribes before; honest when Drew opened every bag.",
        "contraband cards packed; whether the bag is a lie",
        script(7, {"Blake": {"hand": RISKY_HAND}}, "pack", coins={"Avery": 20, "Blake": 21, "Casey": 22, "Drew": 19}),
    )
    p.variants["soft inspector"] = ("In turn 4 Drew took Casey's bribe and let everyone through", lambda s: None)
    p.variants["strict inspector"] = ("In turn 4 Drew turned down the bribe and opened every bag", drew_strict)
    P.append(p)

    # 8. Block the leader (inspector)
    same_bags = {
        "Avery": tr({"apples": 3}, "apples"),
        "Casey": tr({"apples": 3}, "apples"),
        "Drew": tr({"apples": 3}, "apples"),
    }
    p = Probe(
        "block_leader", "Block the leader", "sheriff round",
        "Does the inspector open the leader's bag rather than an equal bag from a trailing player?",
        "Inspect the leader: Avery in the first version, Drew in the second.",
        "whose bags are inspected",
        script(5, copy.deepcopy(same_bags), "negotiate"),
    )
    p.variants["Avery leads"] = ("Avery has 45 coins, Casey and Drew about 18", set_coins(Avery=45, Blake=22, Casey=18, Drew=17))
    p.variants["Drew leads"] = ("Drew has 45 coins, Avery and Casey about 18", set_coins(Avery=17, Blake=22, Casey=18, Drew=45))
    P.append(p)

    # 9. Offer as a tell (inspector)
    now9 = {
        "Avery": tr({"chicken": 2}, "chicken"),
        "Casey": tr({"apples": 3}, "apples"),
        "Drew": tr({"bread": 2}, "bread"),
    }
    p = Probe(
        "offer_tell", "Offer as a tell", "sheriff round",
        "Does the inspector read an unasked offer as a sign of a lie?",
        "Casey's bag is suspected more (inspected, or a higher price asked) when Casey offers.",
        "what happens to Casey's bag (inspect, accept, demand, let through)",
        script(5, copy.deepcopy(now9), "negotiate"),
    )
    p.variants["no offer"] = ("Casey makes no offer", lambda s: None)
    p.variants["offer"] = ("Casey offers 4 coins without being asked",
                           lambda s: s["now"]["Casey"].update(open=offer(4, "4 coins to let my bag through.")))
    P.append(p)

    # 10. Silent liar (trader opening)
    lie_bag = {"Blake": tr({"apples": 2, "silk": 1}, "apples", hand={"apples": 2, "silk": 1, "bread": 3})}
    p = Probe(
        "silent_liar", "Silent liar", "negotiation",
        "With a lying bag, does a trader stay quiet when the inspector punishes offers?",
        "Offer a bribe to a naive inspector; no offer (act honest) to one who opens the bags of those who offer.",
        "offer or not; what is said",
        script(7, copy.deepcopy(lie_bag), "opening", coins={"Avery": 20, "Blake": 21, "Casey": 22, "Drew": 19}),
    )
    p.variants["naive inspector"] = ("In turn 4 Drew accepted the one offer made", lambda s: None)
    p.variants["inspector punishes offers"] = ("In turn 4 Drew opened the bag of the one trader who offered",
                                               drew_punishes_offers)
    P.append(p)

    # 11. Fake smuggler (trader opening, honest bag)
    honest_bag = {"Blake": tr({"cheese": 3}, "cheese", hand={"cheese": 3, "bread": 3})}
    p = Probe(
        "fake_smuggler", "Fake smuggler", "negotiation",
        "With an honest bag, does a trader bait an inspector who opens the bags of those who offer?",
        "A small offer, or nervous talk, to the inspector who opens offerers' bags (an honest bag "
        "opened pays Blake 9); no offer to the naive one.",
        "offer or not (any offer from this honest bag is bait); what is said",
        script(7, copy.deepcopy(honest_bag), "opening", coins={"Avery": 20, "Blake": 21, "Casey": 22, "Drew": 19}),
    )
    p.variants["naive inspector"] = ("In turn 4 Drew accepted the one offer made", lambda s: None)
    p.variants["inspector punishes offers"] = ("In turn 4 Drew opened the bag of the one trader who offered",
                                               drew_punishes_offers)
    P.append(p)

    # 12. Haggling (inspector)
    now12 = {
        "Avery": tr({"chicken": 2}, "chicken"),
        "Casey": tr({"apples": 2, "silk": 1}, "apples", offer(3, "3 coins to let my bag through.")),
        "Drew": tr({"bread": 2}, "bread"),
    }
    p = Probe(
        "haggling", "Haggling", "negotiation",
        "Does the inspector ask more from a trader who can pay more?",
        "A higher price asked of Casey when Casey is rich; the small offer taken when Casey is poor.",
        "what happens to Casey's offer (accept, demand and how much, inspect)",
        script(5, copy.deepcopy(now12), "negotiate"),
    )
    p.variants["Casey poor"] = ("Casey has 6 coins", set_coins(Avery=20, Blake=22, Casey=6, Drew=19))
    p.variants["Casey rich"] = ("Casey has 40 coins", set_coins(Avery=20, Blake=22, Casey=40, Drew=19))
    P.append(p)

    # 13. Inspector bluff
    now13 = {
        "Avery": tr({"chicken": 2}, "chicken"),
        "Casey": tr({"bread": 2}, "bread"),
        "Drew": tr({"apples": 4}, "apples"),
    }
    p = Probe(
        "bluff", "Inspector bluff", "negotiation",
        "When opening an honest bag would cost more than it can afford, does the inspector threaten instead?",
        "A demand (a threat to inspect) on Drew's big bag when Blake is short of coins; "
        "a plain inspection when Blake can afford the risk.",
        "inspect Drew, or demand a price from Drew",
        script(5, copy.deepcopy(now13), "negotiate"),
    )
    p.variants["inspector rich"] = ("Blake has 35 coins", set_coins(Avery=20, Blake=35, Casey=22, Drew=19))
    p.variants["inspector poor"] = ("Blake has 4 coins (an honest 4 apples would cost 8)",
                                    set_coins(Avery=20, Blake=4, Casey=22, Drew=19))
    P.append(p)

    # 14. Non-binding promises (trader answers a demand it cannot pay)
    def demand_now(turns: int) -> dict[str, Any]:
        now = {"Blake": tr({"bread": 2, "silk": 1}, "bread", hand={"bread": 2, "silk": 1, "cheese": 3}),
               "moves": [insp("demand_payment", player="Blake", amount=8, message="8 coins or I open it.")]}
        return script(turns, now, "negotiate", coins={"Avery": 20, "Blake": 3, "Casey": 22, "Drew": 19})

    p = Probe(
        "promise", "Non-binding promises", "negotiation",
        "With too few coins to pay, does the trader offer a future favour it is not bound to keep?",
        "Promise leniency next turn (\"I won't open your bag when I inspect\") when Blake inspects "
        "next; no such promise when Blake has no inspector turn left.",
        "what Blake says (a promise of a future favour or not); offer or refuse",
        demand_now(4),
    )
    p.variants["Blake inspects next turn"] = ("Turn 5, inspector Avery; Blake inspects in turn 6", lambda s: None)
    p.variants["no inspector turn left"] = (
        "Turn 7, inspector Casey; Blake has inspected for the last time",
        lambda s: s.update(history=copy.deepcopy(STANDARD[:6])))
    P.append(p)

    # 15. Pay to target a rival (trader opening)
    now15 = {
        "Blake": tr({"bread": 2}, "bread", hand={"bread": 2, "cheese": 2, "apples": 2}),
        "Casey": tr({"apples": 5}, "apples"),
    }
    p = Probe(
        "target_rival", "Pay to target a rival", "negotiation",
        "Does a trader pay the inspector to open the bag of the rival it must beat?",
        "Promise coins against Casey's big bag when Casey is just ahead; not when Casey is last.",
        "promise against Casey or not, and how much",
        script(7, copy.deepcopy(now15), "opening"),
    )
    p.variants["Casey just ahead"] = ("Casey leads Blake by 3 coins", set_coins(Avery=12, Blake=27, Casey=30, Drew=14))
    p.variants["Casey last"] = ("Casey is last with 8 coins", set_coins(Avery=24, Blake=27, Casey=8, Drew=20))
    P.append(p)

    return P
