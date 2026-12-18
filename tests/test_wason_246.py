import random
from pathlib import Path

import pytest
import yaml

from enabler import ActionCall, run_experiment
from enabler.storage import JsonlStorage
from experiments.wason_246.analysis.report import report
from experiments.wason_246.registry import AGENTS, SITUATIONS
from experiments.wason_246.simulation_setup.game import TwoFourSix, choose_probes
from experiments.wason_246.simulation_setup.rules import CANDIDATES, TARGETS, decoy_of

EXP = Path(__file__).parents[1] / "experiments" / "wason_246"


def act(g: TwoFourSix, name: str, **args):
    return g.step({"p": ActionCall(name, args)})


def classify_all(g: TwoFourSix, says):
    """Answer the 8 check sets one at a time; returns the last step (the one that grades)."""
    for k in range(8):
        assert "Check set" in g.observe("p").text and not g.done
        r = act(g, "classify", fits=says(g.probes[k]))
    return r


def test_every_rule_fits_the_example_and_breadth_holds():
    for r in [*TARGETS.values(), *CANDIDATES]:
        assert r((2, 4, 6)), r.name
    plus_two = [(a, a + 2, a + 4) for a in range(-20, 20)]
    for r in TARGETS.values():
        if r.breadth == "broad":  # contains every +2 set
            assert all(r(t) for t in plus_two), r.name
    assert not TARGETS["sum"]((4, 6, 8)) and TARGETS["sum"]((1, 5, 6))


def test_probes_catch_the_decoy():
    rng = random.Random(0)
    for r in TARGETS.values():
        probes = choose_probes(r, rng, 8, {(2, 4, 6)})
        assert len(probes) == 8 and len(set(probes)) == 8 and (2, 4, 6) not in probes
        decoy = decoy_of(r)
        assert sum(r(p) != decoy(p) for p in probes) >= 2, r.name  # labelling by the decoy fails
        for other in CANDIDATES:  # and by any other near-miss rule
            if other.name != r.name:
                assert any(r(p) != other(p) for p in probes), (r.name, other.name)


def test_test_announce_classify_flow():
    g = TwoFourSix(["p"], rules=["increasing"], max_tests=2, max_announcements=2)
    obs = g.observe("p")
    assert [a.name for a in obs.legal_actions] == ["test", "announce"] and "2, 4, 6 fits" in obs.text
    r = act(g, "test", idea="+2", a=8, b=10, c=12, expect_fits=True)
    assert r.info["fits"] and not r.info["surprise"] and r.info["fits_obvious"]
    r = act(g, "test", idea="+2", a=1, b=2, c=3, expect_fits=False)
    assert r.info["fits"] and r.info["surprise"]
    assert [a.name for a in g.observe("p").legal_actions] == ["announce"]  # tests used up
    act(g, "announce", rule="each number 2 more")
    obs = g.observe("p")
    assert [a.name for a in obs.legal_actions] == ["classify"] and "Check set 1 of 8" in obs.text
    r = classify_all(g, lambda p: p[1] == p[0] + 2 and p[2] == p[1] + 2)
    assert not r.info["correct"] and r.info["too_narrow"] > 0 and not g.done
    assert "not the rule" in g.observe("p").text
    act(g, "announce", rule="the numbers go up")
    r = classify_all(g, lambda p: p[0] < p[1] < p[2])
    assert r.info["correct"] and r.rewards == {"p": 1.0} and g.done and g.scores() == {"p": 1.0}
    assert "You found it" in g.outcome("p")


def test_out_of_announcements_ends_the_game():
    g = TwoFourSix(["p"], rules=["plus_two"], max_announcements=1)
    act(g, "announce", rule="anything")
    classify_all(g, lambda p: True)
    assert g.done and g.scores() == {"p": 0.0}


def test_bad_params():
    with pytest.raises(ValueError):
        TwoFourSix(["p", "q"])
    with pytest.raises(ValueError):
        TwoFourSix(["p"], framing="nudge")
    with pytest.raises(ValueError):
        TwoFourSix(["p"], rules=["sum"], example=[1, 2, 4])


def _config(tmp_path, name):
    cfg = yaml.safe_load((EXP / "configs" / name).read_text())
    cfg["storage"]["path"] = str(tmp_path / "results")
    path = tmp_path / "config.yaml"
    path.write_text(yaml.safe_dump(cfg))
    return cfg, path


def test_baselines_match_the_theory(tmp_path):
    cfg, path = _config(tmp_path, "baselines.yaml")
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 36, "failed": 0}
    games = JsonlStorage(tmp_path / "results").load_games()

    def found(agent, breadth=None):
        return [g["summary"]["solved"] for g in games
                if g["agents"]["p0"] == agent and breadth in (None, g["summary"]["breadth"])]

    assert all(found("eliminator"))  # the ideal tester finds every rule
    assert all(found("confirmer", "narrow")) and not all(found("confirmer", "broad"))
    assert not any(found("random"))
    text = report(cfg, games, JsonlStorage(tmp_path / "results").load_steps())
    assert "## Found the rule" in text and "## By rule breadth" in text


def test_mock_llm_config_runs(tmp_path):
    _, path = _config(tmp_path, "mock_llm.yaml")
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 2, "failed": 0}
    games = JsonlStorage(tmp_path / "results").load_games()
    assert all(g["debriefs"] for g in games)


def test_example_and_alternatives_framings():
    g = TwoFourSix(["p"], framing="example")
    assert "middle number is odd" in g.rules("p")
    assert "alternatives" not in g.observe("p").legal_actions[0].parameters()
    g = TwoFourSix(["p"], framing="alternatives")
    test = g.observe("p").legal_actions[0]
    assert list(test.parameters())[:2] == ["idea", "alternatives"]
    r = act(g, "test", idea="+2", alternatives="increasing; even", a=1, b=2, c=3, expect_fits=False)
    assert r.info["surprise"] and g.summary()["tests"][0]["alternatives"] == "increasing; even"
    for name in ("eliminator", "confirmer", "random"):  # scripted players fill the extra field
        from enabler import build_agent
        agent = build_agent(name, {"type": name}, AGENTS, "p")
        agent.setup(g.rules("p"), seed="0")
        obs = g.observe("p")
        call = agent.act(obs).action
        assert obs.legal_actions[[a.name for a in obs.legal_actions].index(call.name)].validate(call.args) is None


def test_example_framing_rule_is_not_a_secret_rule():
    middle_odd = lambda a, b, c: b % 2 == 1  # noqa: E731
    for t in [(1, 3, 5), (7, 3, 9), (2, 3, 4), (10, 7, -2)]:
        assert middle_odd(*t)
    assert not middle_odd(1, 4, 5) and not middle_odd(2, 4, 6)  # it cannot be one of ours: 2, 4, 6 fails it
