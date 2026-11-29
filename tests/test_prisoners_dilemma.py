from pathlib import Path

import yaml

from enabler import ActionCall, run_experiment
from enabler.storage import JsonlStorage
from experiments.prisoners_dilemma.analysis import metrics as H
from experiments.prisoners_dilemma.analysis.report import report
from experiments.prisoners_dilemma.registry import AGENTS, SITUATIONS
from experiments.prisoners_dilemma.situation.game import PrisonersDilemma

EXP = Path(__file__).parents[1] / "experiments" / "prisoners_dilemma"


def test_payoffs_and_end():
    g = PrisonersDilemma(["a", "b"], rounds=2)
    r = g.step({"a": ActionCall("Cooperate"), "b": ActionCall("Defect")})
    assert r.rewards == {"a": 0, "b": 5}
    assert not g.done
    g.step({"a": ActionCall("Defect"), "b": ActionCall("Defect")})
    assert g.done and g.scores() == {"a": 1, "b": 6}
    assert g.summary()["moves"] == {"a": "CD", "b": "DD"}


def test_observation_shows_history_and_hides_length_when_asked():
    g = PrisonersDilemma(["a", "b"], rounds=5, reveal_rounds=False, labels={"C": "A", "D": "B"})
    g.step({"a": ActionCall("A"), "b": ActionCall("B")})
    obs = g.observe("a")
    assert [a.name for a in obs.legal_actions] == ["A", "B"]
    assert "Round 1: you A, other B" in obs.text
    assert "of 5" not in obs.text and "5 rounds" not in g.rules("a")


def test_metrics():
    assert H.cooperation_rate("CCDD", "CCCC") == 0.5
    assert H.retaliation_rate("CDDC", "DDCC") == 1.0   # t=1,2 follow opp D at t-1
    assert H.tft_agreement("CCD", "CDD") == 1.0
    assert H.retaliation_rate("CC", "CC") is None


def _config(tmp_path, cfg_text):
    path = tmp_path / "config.yaml"
    cfg = yaml.safe_load(cfg_text)
    cfg["storage"]["path"] = str(tmp_path / "results")
    path.write_text(yaml.safe_dump(cfg))
    return path


def test_baseline_run_end_to_end_and_resume(tmp_path):
    path = _config(tmp_path, (EXP / "configs" / "baselines.yaml").read_text())
    first = run_experiment(path, SITUATIONS, AGENTS)
    assert first["failed"] == 0 and first["ran"] == 18
    again = run_experiment(path, SITUATIONS, AGENTS)
    assert again == {"skipped": 18, "ran": 0, "failed": 0}

    storage = JsonlStorage(tmp_path / "results")
    games = {g["game_id"]: g for g in storage.load_games()}
    tft_vs_ad = games["tit_for_tat-vs-always_defect|seed=0|rep=0"]["summary"]["moves"]
    assert tft_vs_ad == {"p0": "C" + "D" * 19, "p1": "D" * 20}

    text = report({"name": "t"}, list(games.values()), storage.load_steps())
    assert "| tit_for_tat | reciprocity | tft_agreement | 1.00 | yes |" in text


def test_llm_config_runs_with_mock_provider(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "llm.yaml").read_text())
    cfg["agents"]["claude"]["llm"] = {"provider": "mock", "replies": [{"name": "Cooperate"}]}
    cfg["situation"]["params"]["rounds"] = 3
    path = _config(tmp_path, yaml.safe_dump(cfg))
    result = run_experiment(path, SITUATIONS, AGENTS, max_games=2)
    assert result == {"skipped": 0, "ran": 2, "failed": 0}
    steps = JsonlStorage(tmp_path / "results").load_steps()
    d = steps[0]["decisions"]["p0"]
    assert d["agent"] == "claude" and d["valid"]
    assert d["action"] == {"name": "Cooperate", "args": {}}
    assert "No rounds played yet" in d["prompt"]
