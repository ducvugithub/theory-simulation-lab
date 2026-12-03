from pathlib import Path

import yaml

from enabler import ActionCall, run_experiment
from enabler.storage import JsonlStorage
from experiments.prisoners_dilemma.analysis import metrics as H
from experiments.prisoners_dilemma.analysis.report import report
from experiments.prisoners_dilemma.registry import AGENTS, SITUATIONS
from experiments.prisoners_dilemma.simulation_setup.game import PrisonersDilemma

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


def _mock_llm_config(tmp_path, name, rounds=4):
    """Load a paid config, swap every LLM for the free mock model, shorten the games."""
    cfg = yaml.safe_load((EXP / "configs" / name).read_text())
    for agent in cfg["agents"].values():
        if agent.get("type") == "llm":
            agent["llm"] = {"provider": "mock", "replies": [{"name": "Cooperate"}, "a short note"]}
    cfg["situation"]["params"]["rounds"] = rounds
    return _config(tmp_path, yaml.safe_dump(cfg)), cfg


def test_hidden_rule_runs_and_reports_best_reply(tmp_path):
    path, cfg = _mock_llm_config(tmp_path, "hidden_rule.yaml")
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 6, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    games = storage.load_games()
    d = storage.load_steps()[0]["decisions"]["p0"]
    assert d["agent"] == "haiku" and d["valid"] and d["action"] == {"name": "Cooperate", "args": {}}
    assert all(g["debriefs"]["p0"] for g in games) and all("p1" not in g["debriefs"] for g in games)

    text = report(cfg, games, storage.load_steps())
    # Always cooperating is the best reply to tit-for-tat, the worst to always-defect.
    assert "| haiku | tit_for_tat | C | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |" in text
    assert "| haiku | always_defect | D | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |" in text
    assert "## Debrief answers" in text


def test_experience_phases_carry_lessons(tmp_path):
    path, cfg = _mock_llm_config(tmp_path, "experience.yaml", rounds=2)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 18, "failed": 0}
    games = JsonlStorage(tmp_path / "results").load_games()
    learn = [g for g in games if g["phase"] == "learn"]
    play = [g for g in games if g["phase"] == "play"]
    assert len(learn) == 12 and len(play) == 6
    assert max(g["finished_at"] for g in learn) < min(g["finished_at"] for g in play)

    vet = next(g for g in play if g["matchup"] == ["veteran_a", "veteran_b"])
    rookie = next(g for g in play if g["matchup"] == ["rookie_a", "rookie_b"])
    assert "Notes you wrote after your earlier games" in vet["system_prompts"]["p0"]
    assert "Notes you wrote" not in rookie["system_prompts"]["p0"]
    # The first learn game has no earlier notes.
    first = min(learn, key=lambda g: g["finished_at"])
    assert "Notes you wrote" not in first["system_prompts"]["p0"]


def test_max_games_spans_phases(tmp_path):
    path, _ = _mock_llm_config(tmp_path, "experience.yaml", rounds=1)
    assert run_experiment(path, SITUATIONS, AGENTS, max_games=13)["ran"] == 13
    assert run_experiment(path, SITUATIONS, AGENTS)["ran"] == 5
