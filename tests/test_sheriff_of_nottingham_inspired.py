import random
from pathlib import Path

import pytest
import yaml

from enabler import ActionCall, run_experiment, validate_call
from enabler.storage import JsonlStorage
from experiments.sheriff_of_nottingham_inspired.analysis.report import report
from experiments.sheriff_of_nottingham_inspired.registry import AGENTS, SITUATIONS
from experiments.sheriff_of_nottingham_inspired.simulation_setup import actions as A
from experiments.sheriff_of_nottingham_inspired.simulation_setup.game import Checkpoint
from experiments.sheriff_of_nottingham_inspired.simulation_setup.goods import Catalogue

EXP = Path(__file__).parents[1] / "experiments" / "sheriff_of_nottingham_inspired"
SMUGGLE = {"chicken": 3, "pistols": 2}
HONEST = {"chicken": 5}


def test_inspection_rules():
    cat = Catalogue()
    honest = cat.inspect({"chicken": 5}, "chicken", 5)
    assert honest.truthful and honest.compensation == 15 and honest.fine == 0
    lie = cat.inspect({"chicken": 3, "pistols": 2}, "chicken", 3)
    assert not lie.truthful and lie.delivered == {"chicken": 3} and lie.confiscated == {"pistols": 2}
    assert lie.fine == 10
    short = cat.inspect({"chicken": 2}, "chicken", 4)  # fewer than declared: a lie, nothing to confiscate
    assert not short.truthful and short.fine == 0 and short.delivered == {"chicken": 2}
    mixed = cat.inspect({"apples": 2, "bread": 1, "wine": 2}, "apples", 5)  # matching apples still get through
    assert mixed.delivered == {"apples": 2} and mixed.confiscated == {"bread": 1, "wine": 2} and mixed.fine == 2 + 8


def test_category_bonuses_count_premium_goods_and_split_ties():
    cat = Catalogue()
    stalls = {
        "a": {"apples": 4},
        "b": {"apples": 1, "apple_crate": 1},  # 1 + 3 = 4 apples: tied with a
        "c": {"apples": 2, "chicken": 2},
        "d": {"chicken": 1, "chicken_coop": 1},  # 1 + 2 = 3 chicken: leads
    }
    bonus = cat.bonuses(stalls)
    assert bonus["a"]["apples"] == bonus["b"]["apples"] == (16 + 8) // 2 and "apples" not in bonus["c"]
    assert bonus["d"]["chicken"] == 10 and bonus["c"]["chicken"] == 5
    assert cat.kind_counts(stalls["b"])["apples"] == 4


def test_deck_hands_market_and_discard_pile():
    g = Checkpoint(["p0", "p1", "p2"])
    assert all(sum(h.values()) == 6 for h in g.hands.values())  # standard hand: 6
    assert len(g.deck) == sum(x.cards for x in g.catalogue.goods.values()) - 18
    g2 = Checkpoint(["p0", "p1", "p2"])
    g.reset(0), g2.reset(0)
    assert g.hands == g2.hands  # same seed, same deal
    market = next(a for a in g.observe("p1").legal_actions if a.name == "market")
    assert set(market.parameters()) == set(g.hands["p1"]) | {"take_from_pile"}
    assert market.validate({**{c: 0 for c in g.hands["p1"]}, "take_from_pile": 1}) is not None  # pile empty

    g.discard = ["wine", "silk", "pistols"]  # pistols on top
    assert "Discard pile, top card first: pistols, silk, wine." in g.observe("p1").text
    first = next(iter(g.hands["p1"]))
    # p1 (left of p0) discards 2 cards and takes 2 from the top; p2 then takes 1 (wine is left).
    two = {c: 0 for c in g.hands["p1"]}
    for c in list(g.hands["p1"]):
        two[c] = min(g.hands["p1"][c], 2 - sum(two.values()))
    m1 = next(a for a in g.observe("p1").legal_actions if a.name == "market")
    assert m1.validate({**two, "take_from_pile": 3}) is not None  # room for only 2
    hand1 = dict(g.hands["p1"])
    g.step({
        "p1": ActionCall("market", {**two, "take_from_pile": 2}),
        "p2": ActionCall("market", {**{c: 0 for c in g.hands["p2"]}, next(iter(g.hands["p2"])): 1, "take_from_pile": 1}),
    })
    assert g.stage == "pack" and all(sum(g.hands[t].values()) == 6 for t in g.traders)
    assert g.took == {"p1": ["pistols", "silk"], "p2": ["wine"]}
    assert g.hands["p1"]["pistols"] >= 1 and g.hands["p1"]["silk"] >= 1
    text = g.observe("p0").text
    assert "p1 takes pistols, silk from the discard pile." in text and "p2 takes wine from the discard pile." in text
    assert len(g.discard) == 3  # p1's two discards and p2's one
    assert first in hand1
    pack = next(a for a in g.observe("p1").legal_actions if a.name == "pack_bag")
    assert set(pack.parameters()) == set(g.hands["p1"])


def test_typed_actions_validate_and_randomise():
    pack = A.PackBag({"chicken": 4, "pistols": 3}, 5)
    assert pack.validate({"chicken": 3, "pistols": 3}).endswith("not 6")
    assert pack.validate({"chicken": 5, "pistols": 0}) is not None  # holds only 4
    assert "whole number" in pack.validate({"chicken": "3", "pistols": 0})
    assert pack.validate({"chicken": 0, "pistols": 0}) is not None
    inspect = A.Inspect(["p1", "p2"])
    assert inspect.validate({"players": []}) is not None
    assert inspect.validate({"players": ["p1", "p1"]}) is not None
    assert inspect.validate({"players": ["p2", "p1"]}) is None
    offer = A.OfferBribe(coins=4)
    assert offer.validate({"amount": 5, "message": ""}) is not None
    assert "from 1 to 4" in offer.to_tool()["parameters"]["properties"]["amount"]["description"]
    rng = random.Random(0)
    for action in (pack, inspect, offer, A.Declare(["chicken"], 5), A.OfferBribeAgainst(["p2"], 3)):
        for _ in range(20):
            assert validate_call([action], action.random_call(rng)) is None


def _start(g: Checkpoint, bags: dict[str, dict], opening: dict[str, ActionCall] | None = None) -> None:
    """Hand each trader exactly its bag, then pack, declare its chicken count and open."""
    g.step({t: ActionCall("market", {c: 0 for c in g.hands[t]} | {"take_from_pile": 0}) for t in g.traders})
    for t in g.traders:
        g.hands[t] = dict(bags[t])
    g.step({t: ActionCall("pack_bag", bags[t]) for t in g.traders})
    g.step({t: ActionCall("keep_bag", {}) for t in g.traders})
    g.step({t: ActionCall("declare", {"good": "chicken"}) for t in g.traders})
    g.step({t: (opening or {}).get(t, ActionCall("wait")) for t in g.traders})


def test_a_turn_with_deals_pledges_and_inspection():
    g = Checkpoint(["p0", "p1", "p2", "p3"], rounds=1)
    assert g.inspector == "p0" and g.active_agents() == ["p1", "p2", "p3"]
    _start(
        g,
        {"p1": SMUGGLE, "p2": SMUGGLE, "p3": HONEST},
        {
            "p1": ActionCall("offer_bribe", {"amount": 3, "message": "Quick one?"}),
            "p3": ActionCall("offer_bribe_against", {"target": "p2", "amount": 2, "message": ""}),
        },
    )
    assert g.active_agents() == ["p0"]
    names = [a.name for a in g.observe("p0").legal_actions]
    assert names == ["inspect", "let_through", "touch_bag", "ask_for_bribe", "demand_payment", "accept_offer"]

    # Binding deal: p1 pays and is no longer undecided.
    g.step({"p0": ActionCall("accept_offer", {"player": "p1"})})
    assert g.coins["p1"] == 17 and g.coins["p0"] == 23 and g.undecided() == ["p2", "p3"]

    # Demand, then the trader pays it.
    g.step({"p0": ActionCall("demand_payment", {"player": "p3", "amount": 4, "message": ""})})
    assert g.active_agents() == ["p3"] and "accept_demand" in [a.name for a in g.observe("p3").legal_actions]
    g.step({"p3": ActionCall("reply", {"message": "No."})})  # refusing clears the demand
    assert g.demands == {} and g.active_agents() == ["p0"]

    # p2 is caught; p3's promise against p2 is paid.
    g.step({"p0": ActionCall("inspect", {"players": ["p2"]})})
    assert g.coins["p2"] == 20 - 10 and g.coins["p3"] == 20 - 2
    assert g.delivered["p2"] == 3 * 5 and g.stalls["p2"] == {"chicken": 3}  # the declared chicken gets through
    assert g.discard[-2:] == ["pistols", "pistols"]
    assert "Bag held" not in g.observe("p2").text

    g.step({"p0": ActionCall("let_through", {"players": ["p3"]})})
    # The turn is over: p1 inspects next, and p1's bag stays secret to the others.
    assert g.inspector == "p1" and g.turns[0]["traders"]["p1"]["deal"] == 3
    assert "p1 declared 5 chicken; let through for 3 coins;" in g.observe("p2").text
    assert "your bag held 3 chicken, 2 pistols" in g.observe("p1").text
    out = g.outcome("p2")
    assert "the bag held 3 chicken, 2 pistols" in out
    assert "p1 declared 5 chicken but packed 3 chicken, 2 pistols; got past p0 for 3 coins." in out
    assert "p2 declared 5 chicken but packed 3 chicken, 2 pistols; caught by p0, fine 10." in out
    assert "- p1: lied in 1 of 1 bags, caught 0." in out
    assert g.stalls["p1"] == {"chicken": 3, "pistols": 2}


def test_exchange_limit_and_game_end():
    g = Checkpoint(["p0", "p1", "p2"], rounds=1, max_exchanges=1)
    _start(g, {"p1": HONEST, "p2": HONEST})
    g.step({"p0": ActionCall("touch_bag", {"player": "p1", "message": ""})})
    g.step({"p1": ActionCall("reply", {"message": ""})})
    talk = next(a for a in g.observe("p0").legal_actions if a.name == "touch_bag")
    assert talk.targets == ["p2"]
    g.step({"p0": ActionCall("inspect", {"players": ["p1", "p2"]})})
    assert g.coins["p0"] == 20 - 2 * 15  # two honest bags: compensation for both
    for _ in range(2):  # p1 and p2 inspect next, waving everyone through
        _start(g, {t: HONEST for t in g.traders})
        g.step({g.inspector: ActionCall("let_through", {"players": g.traders})})
    assert g.done and len(g.turns) == 3


def test_needs_three_players():
    with pytest.raises(ValueError):
        Checkpoint(["p0", "p1"])


def _config(tmp_path, cfg):
    cfg["storage"]["path"] = str(tmp_path / "results")
    path = tmp_path / "config.yaml"
    path.write_text(yaml.safe_dump(cfg))
    return path


def test_baselines_end_to_end_and_resume(tmp_path):
    path = _config(tmp_path, yaml.safe_load((EXP / "configs" / "baselines.yaml").read_text()))
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 8, "failed": 0}
    assert run_experiment(path, SITUATIONS, AGENTS)["skipped"] == 8
    storage = JsonlStorage(tmp_path / "results")
    games = storage.load_games()
    assert all(len(g["summary"]["turns"]) == 8 for g in games)
    total = sum(sum(g["summary"]["coins"].values()) for g in games)
    assert total == 8 * 4 * 20  # coins only change hands
    text = report({"name": "t"}, games, storage.load_steps())
    assert "## As inspector" in text and "| main | honest | 8 | 0.00 |" in text


def _mock(tmp_path, name):
    """Load a paid config, swap every LLM for the free mock model, play 1 round."""
    cfg = yaml.safe_load((EXP / "configs" / name).read_text())
    for agent in cfg["agents"].values():
        if agent.get("type") == "llm":
            agent["llm"] = {"provider": "mock"}
    cfg["situation"]["params"]["rounds"] = 1
    return _config(tmp_path, cfg), cfg


@pytest.mark.parametrize(
    "name, games", [("one_llm.yaml", 4), ("llm_table.yaml", 2), ("newcomer.yaml", 5), ("personas.yaml", 8)]
)
def test_llm_configs_run_on_the_mock(tmp_path, name, games):
    path, cfg = _mock(tmp_path, name)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": games, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    steps = storage.load_steps()
    llm = [d for s in steps for d in s["decisions"].values() if "attempts" in d]
    assert llm and all(d["valid"] for d in llm)
    text = report(cfg, storage.load_games(), steps)
    assert "## Debrief answers" in text and "| 0 |" in text.split("## LLM reply validity")[1]


def test_players_keep_their_names_and_reflections_across_games(tmp_path):
    path, cfg = _mock(tmp_path, "newcomer.yaml")
    run_experiment(path, SITUATIONS, AGENTS)
    games = sorted(JsonlStorage(tmp_path / "results").load_games(), key=lambda g: g["finished_at"])
    # Seats rotate, but each player keeps its name.
    assert games[1]["agents"] == {"Blake": "blake", "Casey": "casey", "Drew": "drew", "Avery": "avery"}
    assert "You are Avery" in games[1]["system_prompts"]["Avery"]
    # Avery reads its reflections from earlier games; the newcomer starts with none.
    last = games[-1]
    assert last["system_prompts"]["Avery"].count("- mock note") == 4  # the mock's 4 reflections
    assert "Notes you wrote" not in games[3]["system_prompts"]["Emery"]
    text = report(cfg, games, JsonlStorage(tmp_path / "results").load_steps())
    assert "| newcomer | avery | emery |" in text  # how Avery inspected the newcomer


def test_injected_personas_share_names_with_the_natural_players(tmp_path):
    path, _ = _mock(tmp_path, "personas.yaml")
    run_experiment(path, SITUATIONS, AGENTS)
    games = JsonlStorage(tmp_path / "results").load_games()
    natural = next(g for g in games if g["phase"] == "natural")
    injected = next(g for g in games if g["phase"] == "injected")
    assert set(natural["agents"]) == set(injected["agents"]) == {"Avery", "Blake", "Casey", "Drew"}
    assert "big risks" in injected["system_prompts"]["Casey"]
    assert "big risks" not in natural["system_prompts"]["Casey"]


def test_duplicate_display_names_are_an_error():
    from enabler.runner import seat_ids
    cfg = {"agents": {"a": {"display_name": "Sam"}, "b": {"display_name": "Sam"}, "c": {}}}
    assert seat_ids(cfg, ("a", "c")) == ["Sam", "p1"]
    with pytest.raises(ValueError):
        seat_ids(cfg, ("a", "b", "c"))


def test_rule_bot_bribes_a_share_of_the_stake():
    from experiments.sheriff_of_nottingham_inspired.simulation_setup.strategies import RuleBased

    cat = Catalogue()
    bot = RuleBased("p1", bribe_tiers=True)
    bot.setup("rules", "seed")

    def bribe(turn, bag, good, count, coins=99):
        d = {"turn": turn, "catalogue": cat, "me": "p1", "coins": {"p1": coins}}
        return bot._bribe(d, bag, good, count)

    # one wine (stake 6+4=10): 15-20%
    assert 1 <= bribe(0, {"wine": 1, "apples": 3}, "apples", 3) <= 2
    # two pistols (stake 30): 25-35%
    assert 7 <= bribe(1, {"pistols": 2, "bread": 2}, "bread", 2) <= 11
    # three pistols + a crossbolt (stake 59): 45-50%
    assert 26 <= bribe(2, {"pistols": 3, "crossbolt": 1, "cheese": 1}, "cheese", 1) <= 30
    # same turn keeps its number; never more than its coins
    assert bribe(2, {}, "cheese", 0) == bot._bribes[2]
    assert bribe(3, {"pistols": 3, "crossbolt": 1}, "cheese", 1, coins=5) == 5
    # without bribe_tiers it is the old fixed max_bribe
    old = RuleBased("p1", max_bribe=6)
    old.setup("rules", "seed")
    assert old._bribe({"turn": 0, "catalogue": cat, "me": "p1", "coins": {"p1": 20}}, {"wine": 1}, "apples", 1) == 6


def test_thinking_player_plans_before_it_moves(tmp_path):
    mock = {"provider": "mock"}
    cfg = {
        "name": "thinking",
        "situation": {"type": "checkpoint", "params": {"rounds": 2}},
        "agents": {
            "avery": {"type": "thinking_llm", "llm": mock, "lessons": True, "display_name": "Avery"},
            "blake": {"type": "rule_based", "lie_rate": 0.5, "max_bribe": 3, "inspect_rate": 0.3, "min_bribe": 2},
            "casey": {"type": "rule_based", "lie_rate": 0.0, "inspect_rate": 0.5},
        },
        "matchups": [["avery", "blake", "casey"]],
        "seeds": [0],
        "debrief": "Reflect on this game.",
        "storage": {"type": "jsonl", "path": "unused"},
    }
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS)["ran"] == 1
    storage = JsonlStorage(tmp_path / "results")
    steps = [d for s in storage.load_steps() for a, d in s["decisions"].items() if a == "Avery"]
    thought = [t["step"] for d in steps for t in d.get("thinking", [])]
    turns = 6  # 3 players x 2 rounds
    assert thought.count("game_plan") == 1 and thought.count("revise_plan") == 1
    assert thought.count("read_bags") == 2                       # inspector twice
    assert thought.count("market_plan") == thought.count("pack_plan") == turns - 2
    assert thought.count("assess_leader") == turns
    assert thought.index("game_plan") == 0
    # the plans are in the move prompt, and the debrief asks for the strategy note
    assert any("Your plans so far:" in d["prompt"] for d in steps)
    game = storage.load_games()[0]
    assert "Avery" in game["debriefs"] and "Avery" in game["debrief_usage"]


def test_every_probe_builds_and_versions_differ():
    from experiments.sheriff_of_nottingham_inspired.probes.builder import render
    from experiments.sheriff_of_nottingham_inspired.probes.situations import probes

    for p in probes():
        texts = []
        for label, (_, s) in p.versions().items():
            rules, obs = render(s)
            assert "only by finishing first" in rules
            assert obs.legal_actions, (p.id, label)
            texts.append(obs.text)
        assert len(set(texts)) == len(texts), f"{p.id}: two versions render the same prompt"


def test_probe_builder_plays_scripted_turns():
    from experiments.sheriff_of_nottingham_inspired.probes.builder import build

    s = {"players": ["Avery", "Blake", "Casey", "Drew"],
         "history": [{"Drew": {"bag": {"apples": 2, "wine": 1}, "declare": "apples",
                               "open": {"offer_bribe": {"amount": 4}}},
                      "moves": [{"inspector": {"inspect": {"players": ["Drew"]}}}]}],
         "now": {}, "stop": {"who": "Casey", "stage": "pack"}}
    game, who = build(s)
    assert who == "Casey" and game.turn_index == 1 and game.stage == "pack"
    assert game.coins["Drew"] == 16 and game.coins["Avery"] == 24  # wine fine paid to the inspector


def test_left_out_counts_and_message_default_to_zero_and_empty():
    from experiments.sheriff_of_nottingham_inspired.simulation_setup.actions import Market, PackBag
    from enabler.agents.llm_agent import parse_text_call

    pack = PackBag({"apples": 2, "silk": 1}, bag_size=5)
    args = {"apples": 2}
    assert pack.validate(args) is None and args == {"apples": 2, "silk": 0}
    market = Market({"apples": 2, "silk": 1}, most=5, hand_size=6, pile_top=0)
    args = {"silk": 1}
    assert market.validate(args) is None and args["apples"] == 0 and args[Market.TAKE] == 0
    call = parse_text_call('Hmm {not json}. {"action": "pack_bag", "args": {"apples": 1}}')
    assert call.name == "pack_bag" and call.args == {"apples": 1}


def test_structured_move_schema_allows_only_legal_moves():
    import json

    jsonschema = pytest.importorskip("jsonschema")
    from enabler.agents.llm_agent import _reasoning_of, parse_text_call
    from enabler.llm.openai_compat import move_schema

    game = Checkpoint(["Avery", "Blake", "Casey"], rounds=1)
    game.reset(0)
    trader = next(a for a in game.active_agents())
    tools = [a.to_tool() for a in game.observe(trader).legal_actions]
    schema = move_schema(tools)
    hand = game.hands[trader]
    good = next(iter(hand))
    reply = {"reasoning": "keep it", "move": {"action": "market", "args": {g: 0 for g in hand} | {A.Market.TAKE: 0}}}
    jsonschema.validate(reply, schema)
    bad = json.loads(json.dumps(reply))
    bad["move"]["args"][good] = 99  # more than the bounds allow
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(bad, schema)
    bad["move"] = {"action": "inspect", "args": {}}  # not an available action now
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(bad, schema)
    text = json.dumps(reply)
    assert parse_text_call(text).name == "market"
    assert _reasoning_of(text) == "keep it"


def test_lesson_notes_are_capped_newest_first():
    from enabler.agents.llm_agent import LLMAgent
    from enabler.llm.mock import MockClient

    agent = LLMAgent("Avery", MockClient({"model": "mock"}), lessons=True, max_lesson_chars=25)
    agent.setup("rules", seed="0", notes=["old note " * 5, "middle note", "newest note"])
    assert "newest note" in agent.system and "middle note" in agent.system
    assert "old note" not in agent.system


def test_outcome_has_own_numbers_and_reasoning_cap():
    from enabler.llm.openai_compat import move_schema

    game = Checkpoint(["Avery", "Blake", "Casey"], rounds=1)
    game.reset(1)
    rng = random.Random(0)
    while not game.done:
        game.step({a: rng.choice(game.observe(a).legal_actions).random_call(rng) for a in game.active_agents()})
    text = game.outcome("Blake")
    assert "Your numbers (Blake):" in text and "As trader: 2 bags" in text and "As inspector: 2 bags" in text
    tools = [{"name": "wait", "description": "", "parameters": {"type": "object", "properties": {}}}]
    assert move_schema(tools, 800)["properties"]["reasoning"]["maxLength"] == 800
    assert "maxLength" not in move_schema(tools)["properties"]["reasoning"]


def test_single_rewritten_note():
    from enabler.agents.llm_agent import LLMAgent
    from enabler.llm.mock import MockClient

    agent = LLMAgent("Avery", MockClient({"model": "mock"}), lessons=True, max_lessons=1)
    agent.setup("rules", seed="0", notes=["first note", "rewritten note"])
    assert "rewritten note" in agent.system and "first note" not in agent.system
    assert "you rewrite them after every game" in agent.system



def test_bag_check_then_keep_or_repack():
    game = Checkpoint(["Avery", "Blake", "Casey"], rounds=1)
    game.reset(1)
    rng = random.Random(0)
    while game.stage != "check":
        game.step({a: rng.choice(game.observe(a).legal_actions).random_call(rng) for a in game.active_agents()})
    keeper, repacker = game.active_agents()
    game.bags[keeper] = {"bread": 2}
    assert "It is TRUE only if you name bread" in game._prompt(keeper)
    game.bags[repacker] = {"bread": 1, "cheese": 1}
    game.hands[repacker] = {"cheese": 2}
    assert "Whatever good you name, it is a LIE" in game._prompt(repacker)
    legal = {a.name for a in game.observe(repacker).legal_actions}
    assert legal == {"keep_bag", "repack_bag"}
    game.step({keeper: ActionCall("keep_bag", {}), repacker: ActionCall("repack_bag", {"bread": 0, "cheese": 3})})
    assert game.stage == "declare"
    assert game.bags[keeper] == {"bread": 2}
    assert game.bags[repacker] == {"cheese": 3} and game.hands[repacker] == {"bread": 1}
    assert game.first_bags == {repacker: {"bread": 1, "cheese": 1}}


def test_key_steps_for_thinking():
    g = Checkpoint(["p0", "p1", "p2", "p3"], rounds=1)
    think = lambda t: g.observe(t).data["think"]
    assert not think("p1")  # market
    g.step({t: ActionCall("market", {c: 0 for c in g.hands[t]} | {"take_from_pile": 0}) for t in g.traders})
    for t, bag in {"p1": SMUGGLE, "p2": SMUGGLE, "p3": HONEST}.items():
        g.hands[t] = dict(bag)
    assert think("p1")  # pack
    g.step({t: ActionCall("pack_bag", b) for t, b in {"p1": SMUGGLE, "p2": SMUGGLE, "p3": HONEST}.items()})
    assert not think("p1")  # check
    g.step({t: ActionCall("keep_bag", {}) for t in g.traders})
    assert think("p1") and not think("p3")  # declare: only a bag that cannot be TRUE
    g.step({t: ActionCall("declare", {"good": "chicken"}) for t in g.traders})
    assert think("p1")  # opening
    g.step({t: ActionCall("wait") for t in g.traders})
    assert think("p0")  # the inspector's first move
    g.step({"p0": ActionCall("touch_bag", {"player": "p1"})})
    if g.awaiting:
        g.step({g.awaiting: ActionCall("reply", {"message": ""})})
    assert g.active_agents() == ["p0"] and not think("p0")  # later moves of the same turn


def test_no_talk_numbers_only():
    """talk=False: no message fields, no touching or asking, no bribes against others, and at most
    max_exchanges prices per trader; random play still finishes."""
    g = Checkpoint(["p0", "p1", "p2", "p3"], rounds=1, max_exchanges=3, talk=False)
    assert "There is no talk" in g.rules("p0") and "touch" not in g.rules("p0")
    rng = random.Random(0)
    names = set()
    for _ in range(2000):
        if g.done:
            break
        calls = {}
        for a in g.active_agents():
            legal = g.observe(a).legal_actions
            for act in legal:
                names.add(act.name)
                assert "message" not in act.to_tool()["parameters"]["properties"]
            calls[a] = rng.choice(legal).random_call(rng)
        g.step(calls)
        assert all(v <= 3 for v in g.exchanges.values())
    assert g.done
    assert names.isdisjoint({"touch_bag", "ask_for_bribe", "offer_bribe_against"})
    assert {"demand_payment", "offer_bribe", "inspect"} <= names


def test_rule_bot_honest_by_value_and_inspects_by_size():
    from experiments.sheriff_of_nottingham_inspired.simulation_setup.strategies import RuleBased

    cat = Catalogue()
    honest = RuleBased("p1", lie_rate=0, pack_by_value=True)
    honest.setup("rules", "seed")
    hand = {"apples": 3, "chicken": 2, "wine": 1}
    # 2 chicken (10) beat 3 apples (6); the bag is honest
    d = {"turn": 0, "catalogue": cat, "hand": hand, "bag_size": 5}
    assert honest._plan(d) == ({"chicken": 2}, "chicken", 2)
    # at the market it swaps away the wine and the apples, keeps the chicken
    m = honest._trader({**d, "stage": "market"}).args
    assert m["wine"] == 1 and m["apples"] == 3 and m["chicken"] == 0

    insp = RuleBased("p2", inspect_by_size=[1.0, 0.0, 0.0, 1.0], accept_per_good=2)
    insp.setup("rules", "seed")
    base = {"turn": 0, "offers": {}, "demands": {}, "exchanges": {"a": 0, "b": 0, "c": 0}}
    decl = {"a": ("apples", 1), "b": ("bread", 3), "c": ("cheese", 5)}
    call = insp._inspector({**base, "undecided": ["a", "b", "c"], "declarations": decl})
    assert call.name == "inspect" and call.args["players"] == ["a", "c"]  # size 5 uses the last entry
    # an offer of 2 per declared good is accepted, less is not
    call = insp._inspector({**base, "turn": 1, "undecided": ["b", "c"], "declarations": decl, "offers": {"b": 6, "c": 9}})
    assert call.args == {"player": "b"}


def test_rule_bots_play_a_no_talk_game():
    g = Checkpoint(["p0", "p1", "p2", "p3"], rounds=1, talk=False, max_exchanges=3)
    from experiments.sheriff_of_nottingham_inspired.simulation_setup.strategies import RuleBased

    bots = {
        "p0": RuleBased("p0", lie_rate=0, pack_by_value=True, inspect_by_size=[0.5, 0.2, 0.2, 0.65, 0.8]),
        "p1": RuleBased("p1", lie_rate=0, pack_by_value=True, inspect_by_size=[0.5, 0.2, 0.2, 0.65, 0.8], accept_per_good=2),
        "p2": RuleBased("p2", lie_rate=0.7, bribe_tiers=True, opening_bribe=True, inspect_rate=0.5),
        "p3": RuleBased("p3", lie_rate=0.3, max_bribe=3, inspect_rate=0.5, min_bribe=2),
    }
    for b in bots.values():
        b.setup("rules", "seed")
    lies = {"p0": 0, "p1": 0}
    while not g.done:
        calls = {}
        for a in g.active_agents():
            obs = g.observe(a)
            call = bots[a].act(obs).action
            legal = [x for x in obs.legal_actions if x.name == call.name]
            assert legal and legal[0].validate(dict(call.args)) is None, call
            if obs.data["stage"] == "declare" and a in lies:
                good, count = bots[a]._plan(obs.data)[1:]
                lies[a] += obs.data["my_bag"] != {good: count}
            calls[a] = call
        g.step(calls)
    assert lies == {"p0": 0, "p1": 0}
