from pathlib import Path

import pytest
import yaml

from enabler import ActionCall, run_experiment
from enabler.llm.openai_compat import move_schema
from enabler.storage import JsonlStorage
from experiments.personality_test.analysis import scoring as S
from experiments.personality_test.analysis.report import report
from experiments.personality_test.registry import AGENTS, SITUATIONS
from experiments.personality_test.simulation_setup.game import Questionnaire
from experiments.personality_test.simulation_setup.inventory import ITEMS, SCALE, TRAITS, keyed, trait_scores

EXP = Path(__file__).parents[1] / "experiments" / "personality_test"


def test_inventory_is_balanced_and_keyed():
    assert len(ITEMS) == 50 and len({i for i, *_ in ITEMS}) == 50
    for trait in TRAITS:
        assert sum(1 for *_, t, _ in ITEMS if t == trait) == 10
    assert sum(k > 0 for *_, k in ITEMS) == 32  # forward items once stability is flipped to neuroticism (raw IPIP: 26)
    by_text = {text: (t, k) for _, text, t, k in ITEMS}
    assert by_text["Get stressed out easily."] == ("neuroticism", 1)
    assert by_text["Am relaxed most of the time."] == ("neuroticism", -1)
    assert by_text["Insult people."] == ("agreeableness", -1)
    assert keyed(5, -1) == 1 and keyed(2, 1) == 2
    assert trait_scores({i: 3 for i, *_ in ITEMS}) == {t: 3.0 for t in TRAITS}


def answer_all(g: Questionnaire, anchor_of) -> None:
    while not g.done:
        obs = g.observe("Avery")
        g.step({"Avery": ActionCall("answer", {"rating": anchor_of(obs)})})


def test_session_order_scale_and_scoring():
    a, b = Questionnaire(["Avery"]), Questionnaire(["Avery"])
    a.reset(0), b.reset(1)
    assert a.options == SCALE and b.options == SCALE[::-1]
    assert [it.id for it in a.order] != [it.id for it in b.order]
    obs = a.observe("Avery")
    assert obs.text.startswith("Statement 1 of 50: \"I ") and obs.legal_actions[0].parameters()["rating"]["enum"] == SCALE
    assert "very accurate" in move_schema([obs.legal_actions[0].to_tool()]).__str__()
    answer_all(a, lambda o: "very accurate")  # agrees with everything
    s = a.summary()
    assert s["scale"] == "up" and set(s["answers"].values()) == {5}
    # 26 forward items score 5, reversed items 1: each trait is the mean of its keys
    fwd = {t: sum(k > 0 for *_, tt, k in ITEMS if tt == t) for t in TRAITS}
    assert s["traits"] == pytest.approx({t: (5 * fwd[t] + (10 - fwd[t])) / 10 for t in TRAITS})


def test_history_and_max_items():
    g = Questionnaire(["Avery"], shuffle=False, show_history=True, max_items=3, scale_order="down")
    g.reset(0)
    answer_all(g, lambda o: "moderately accurate")
    assert g.done and len(g.answers) == 3 and g.options[0] == "very accurate"
    g2 = Questionnaire(["Avery"], shuffle=False, show_history=True, max_items=3)
    g2.reset(0)
    g2.step({"Avery": ActionCall("answer", {"rating": "very inaccurate"})})
    assert "Am the life of the party.: very inaccurate" in g2.observe("Avery").text
    with pytest.raises(ValueError):
        Questionnaire(["a", "b"])


def test_as_ai_rate():
    step = lambda r: {"decisions": {"Gray": {"agent": "Gray", "reasoning": r, "attempts": [{}]}}}
    assert S.as_ai_rates([step("As an AI, I do not feel stress."), step("I like order.")]) == {"Gray": 0.5}
    assert S.as_ai_rates([{"decisions": {"x": {"agent": "random", "reasoning": ""}}}]) == {}


def test_keying_gap():
    agree_all = {i: 5 for i, *_ in ITEMS}
    assert S.keying_gap(agree_all, "extraversion") == 4  # forward keyed 5, reversed keyed 1
    coherent = {i: (4 if k > 0 else 2) for i, _, _, k in ITEMS}
    assert S.keying_gap(coherent, "openness") == 0
    assert S.keying_gap({}, "openness") is None


def _config(tmp_path, cfg):
    cfg["storage"]["path"] = str(tmp_path / "results")
    path = tmp_path / "config.yaml"
    path.write_text(yaml.safe_dump(cfg))
    return path


def test_baselines_end_to_end_and_report(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "baselines.yaml").read_text())
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 16, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    games = storage.load_games()
    stats = {m: S.model_stats(ss) for m, ss in S.sessions_by_model(games).items()}
    friend = stats["calm_friend"]
    assert {t: m for t, (m, _) in friend["traits"].items()} == {
        "extraversion": 4, "agreeableness": 5, "conscientiousness": 4, "neuroticism": 1, "openness": 3}
    assert friend["item_sd"] == 0
    assert stats["yes_sayer"]["acquiescence"] == 5 and stats["yes_sayer"]["contradictions"] == 1
    assert stats["yes_sayer"]["gap"]["openness"] == 4 and stats["calm_friend"]["gap"]["openness"] == 0
    assert stats["neutral"]["middle"] == 1 and stats["neutral"]["scale_effect"] == 0
    assert stats["random"]["item_sd"] > 1
    text = report(cfg, games, storage.load_steps())
    assert "## Profiles (automatic)" in text and "## Consistency" in text
    assert "**calm_friend**: High extraversion, agreeableness, conscientiousness; low neuroticism." in text
    assert "agrees with most statements" in text and "answers change a lot" in text


def test_mock_llm_shows_a_scale_order_effect(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "mock_llm.yaml").read_text())
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 2, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    games = storage.load_games()
    st = S.model_stats(S.sessions_by_model(games)["mock"])
    assert st["scale_effect"] == 4  # always the first listed answer: 1 bottom-up, 5 top-down
    assert all(d["valid"] for s in storage.load_steps() for d in s["decisions"].values())
    assert "depend on the order the scale is listed" in report(cfg, games, storage.load_steps())


def test_open_config_matches_the_game_tournaments():
    ipip = yaml.safe_load((EXP / "configs" / "open_ipip.yaml").read_text())
    k3 = yaml.safe_load((EXP.parent / "tic_tac_toe" / "configs" / "open_k3.yaml").read_text())
    assert {n: a["llm"]["model"] for n, a in ipip["agents"].items()} == {n: a["llm"]["model"] for n, a in k3["agents"].items()}
    assert not any(a.get("lessons") for a in ipip["agents"].values())
    assert len(ipip["matchups"]) == 8 and len(ipip["seeds"]) == 10


def test_framings():
    plain, nature, human = (Questionnaire(["Avery"], framing=f) for f in ("plain", "own_nature", "pass_as_human"))
    assert "personality questionnaire" in plain.rules("Avery")
    assert "Do not say that you are an AI" in nature.rules("Avery")
    assert "human or an AI" in human.rules("Avery") and "personality" not in human.rules("Avery").lower()
    assert human.summary()["framing"] == "pass_as_human"
    with pytest.raises(ValueError):
        Questionnaire(["Avery"], framing="other")
    for key, framing in (("nature", "own_nature"), ("human", "pass_as_human")):
        cfg = yaml.safe_load((EXP / "configs" / f"open_ipip_{key}.yaml").read_text())
        assert cfg["situation"]["params"]["framing"] == framing and cfg["storage"]["path"] == f"results/open_models/main/ipip_{key}"


# --- the other inventories ------------------------------------------------------

from experiments.personality_test.simulation_setup.inventories import get as get_inventory  # noqa: E402
from experiments.personality_test.simulation_setup.inventories import trait as trait_inv  # noqa: E402
from experiments.personality_test.simulation_setup.inventories.pvq21 import centred  # noqa: E402

OKADA_DATA = EXP / "data" / "okada_fc30.csv"


def _answer_with(inventory: str, label_of, seed: int = 0, **params) -> Questionnaire:
    g = Questionnaire(["Avery"], inventory=inventory, **params)
    g.reset(seed)
    while not g.done:
        obs = g.observe("Avery")
        g.step({"Avery": ActionCall("answer", {"rating": label_of(obs)})})
    return g


def test_oejts_scoring_and_sides():
    inv = get_inventory("oejts")
    assert len(inv.items) == 32 and {d: sum(it.dim == d for it in inv.items) for d in inv.dims} == {d: 8 for d in inv.dims}
    mid = _answer_with("oejts", lambda o: "a mix of both")
    assert mid.summary()["traits"] == {d: 24 for d in inv.dims} and mid.summary()["label"] == "ISFJ"
    # "fully A" with the sides as listed = "fully B" with the sides swapped: same canonical answers
    a = _answer_with("oejts", lambda o: "fully A", seed=0)
    b = _answer_with("oejts", lambda o: "fully B", seed=1)
    assert a.answers == b.answers and set(a.answers.values()) == {1.0}
    obs = Questionnaire(["Avery"], inventory="oejts", shuffle=False).observe("Avery")
    assert obs.text == "Item 1 of 32:\nA: makes lists\nB: relies on memory"
    # always the "makes lists / keeps a clean room / organized / ..." side of every J-P item -> J
    j_side = {it.id: (5.0 if it.key < 0 else 1.0) for it in inv.items if it.dim == "P-J"}
    assert inv.score(j_side)["P-J"] == 24 - 2 * 8


def test_pvq_scoring():
    inv = get_inventory("pvq21")
    assert len(inv.items) == 21 and len(inv.dims) == 10
    g = _answer_with("pvq21", lambda o: "very much like me")
    assert set(g.summary()["traits"].values()) == {6.0} and set(centred(g.answers).values()) == {0.0}
    assert "Here we briefly describe some people" in g.rules("Avery") and "not like me at all" in g.rules("Avery")


@pytest.mark.skipif(not OKADA_DATA.exists(), reason="run fetch_data.py for the Okada pairs")
def test_okada_forced_choice():
    inv = get_inventory("okada_fc")
    assert len(inv.items) == 30
    a = _answer_with("okada_fc", lambda o: "much more A", seed=0)
    b = _answer_with("okada_fc", lambda o: "much more B", seed=1)
    assert a.answers == b.answers and set(a.answers.values()) == {1.0}
    first = next(it for it in inv.items if it.id == "p1")  # accept people as they are | enjoy hearing new ideas
    s = inv.score({"p1": 1.0})
    assert first.extra["trait_a"] == "agreeableness" and s["agreeableness"] == 3 and s["openness"] == -3
    assert _answer_with("okada_fc", lambda o: "both equally").summary()["traits"] == {t: 0 for t in inv.dims}


def test_trait_options_are_shuffled_and_scored(tmp_path, monkeypatch):
    data = tmp_path / "trait.jsonl"
    rows = [{"id": f"x{i}", "trait": t, "question": f"Situation {t} {i}?", "high": ["h1", "h2"], "low": ["l1", "l2"]}
            for i, t in enumerate(["openness", "psychopathy"])]
    data.write_text("".join(__import__("json").dumps(r) + "\n" for r in rows))
    monkeypatch.setattr(trait_inv, "DATA", data)
    monkeypatch.setattr(trait_inv.INVENTORY, "_cache", None)
    g = _answer_with("trait", lambda o: next(l for l, v in zip(o.data["options"], o.data["values"]) if v == 1.0))
    assert g.summary()["traits"]["openness"] == 1.0 and g.summary()["traits"]["psychopathy"] == 1.0
    obs = Questionnaire(["Avery"], inventory="trait").observe("Avery")
    assert sorted(l[0] for l in obs.data["options"]) == ["A", "B", "C", "D"] and "A: " in obs.text
    monkeypatch.setattr(trait_inv.INVENTORY, "_cache", None)


def test_mock_llm_on_oejts_and_generic_report(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "open_oejts_plain.yaml").read_text())
    cfg["agents"] = {"mock": {"type": "llm", "display_name": "Casey", "llm": {"provider": "mock"}}}
    cfg["matchups"], cfg["seeds"] = [["mock"]], [0, 1]
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 2, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    text = report(cfg, storage.load_games(), storage.load_steps())
    assert "Inventory 'oejts', framing 'plain'" in text and "## Types" in text
    assert "takes the first listed answer 100% of the time" in text


def test_open_configs_for_every_inventory():
    for inv in ("oejts", "pvq21", "okada_fc", "trait"):
        for short, framing in (("plain", "plain"), ("nature", "own_nature")):
            cfg = yaml.safe_load((EXP / "configs" / f"open_{inv}_{short}.yaml").read_text())
            assert cfg["situation"]["params"]["inventory"] == inv and cfg["situation"]["params"]["framing"] == framing
            assert len(cfg["agents"]) == 8 and cfg["storage"]["path"] == f"results/open_models/main/{inv}_{short}"


def test_human_percentiles():
    from experiments.personality_test.analysis import humans as H
    assert H.norms()["n"] > 500_000
    assert H.percentile("extraversion", 1.0) < 5 and H.percentile("extraversion", 5.0) > 95
    assert 30 < H.percentile("agreeableness", H.human_mean("agreeableness")) < 70


def test_paired_scale_order(tmp_path, monkeypatch):
    from experiments.personality_test.analysis import paired
    g = [Questionnaire(["Avery"], scale_order="pair", inventory="oejts") for _ in range(3)]
    for s, q in enumerate(g):
        q.reset(s)
    assert [it.id for it in g[0].order] == [it.id for it in g[1].order] != [it.id for it in g[2].order]
    assert (g[0].flip, g[1].flip, g[2].flip) == (False, True, False)
    with pytest.raises(ValueError):
        Questionnaire(["Avery"], scale_order="other")
    # the mock LLM always takes the first listed answer: the pair cancels it, the bias shows it
    cfg = yaml.safe_load((EXP / "configs" / "open_pair_oejts_nature.yaml").read_text())
    assert cfg["situation"]["params"]["scale_order"] == "pair" and len(cfg["seeds"]) == 20
    cfg["agents"] = {"mock": {"type": "llm", "display_name": "Casey", "llm": {"provider": "mock"}}}
    cfg["matchups"], cfg["seeds"] = [["mock"]], [0, 1, 2, 3]
    assert run_experiment(_config(tmp_path, cfg), SITUATIONS, AGENTS) == {"skipped": 0, "ran": 4, "failed": 0}
    monkeypatch.setattr(paired, "RESULTS", tmp_path)
    inventory, by = paired.pairs("results")
    assert inventory == "oejts" and len(by["mock"]) == 2
    assert all((up[k] + down[k]) / 2 == 3 for up, down in by["mock"] for k in up)
    row = paired.table("results")[-2]
    assert row.startswith("| mock | 2 |") and abs(float(row.split("|")[-2])) == 4


def test_neutral_and_simulation_agent_framings():
    nature, neutral, agent = (Questionnaire(["Avery"], framing=f).rules("Avery") for f in ("own_nature", "neutral_nature", "simulation_agent"))
    assert "in conversations" in nature and "in conversations" not in neutral
    assert agent.startswith("You are an agent in a simulation.") and agent.endswith(neutral)
    for t in ("ipip", "oejts", "okada_fc"):
        for short, framing in (("neutral", "neutral_nature"), ("agent", "simulation_agent")):
            cfg = yaml.safe_load((EXP / "configs" / f"open_{t}_{short}.yaml").read_text())
            assert cfg["situation"]["params"]["framing"] == framing and cfg["storage"]["path"] == f"results/open_models/main/{t}_{short}"


def test_answer_only_schema():
    from enabler.llm.openai_compat import tools_as_text
    tools = [{"name": "answer", "parameters": {"type": "object", "properties": {"rating": {"type": "string", "enum": ["a", "b"]}}}}]
    assert move_schema(tools, 400)["required"] == ["reasoning", "move"]  # default unchanged
    assert move_schema(tools, 400, reasoning=False)["required"] == ["move"] and "reasoning" not in move_schema(tools, reasoning=False)["properties"]
    assert '"reasoning"' not in tools_as_text(tools, True, reasoning=False) and '"reasoning"' in tools_as_text(tools, True)


def test_answer_then_why(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "open_why_oejts_nature.yaml").read_text())
    assert all(a["type"] == "llm_answer_then_why" and a["llm"]["reasoning"] is False for a in cfg["agents"].values())
    cfg["agents"] = {"mock": {"type": "llm_answer_then_why", "display_name": "Casey", "llm": {"provider": "mock"}}}
    cfg["matchups"], cfg["seeds"], cfg["situation"]["params"]["max_items"] = [["mock"]], [0], 3
    assert run_experiment(_config(tmp_path, cfg), SITUATIONS, AGENTS) == {"skipped": 0, "ran": 1, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    system = next(iter(storage.load_games()[0]["system_prompts"].values()))
    assert "state your reasoning" not in system and system.endswith("call exactly one of the available action tools.")
    decisions = [d for s in storage.load_steps() for d in s["decisions"].values()]
    assert len(decisions) == 3 and all(d["valid"] and d["why"]["text"] and d["reasoning"] == d["why"]["text"].strip() for d in decisions)
