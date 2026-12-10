from pathlib import Path

import pytest
import yaml

from enabler import ActionCall, run_experiment
from enabler.llm.openai_compat import move_schema
from enabler.storage import JsonlStorage
from experiments.k_in_a_row.analysis.report import report
from experiments.k_in_a_row.registry import AGENTS, SITUATIONS
from experiments.k_in_a_row.simulation_setup.board import Board
from experiments.k_in_a_row.simulation_setup.game import KInARow

EXP = Path(__file__).parents[1] / "experiments" / "k_in_a_row"


def play(g: KInARow, cells: list[str]):
    out = []
    for cell in cells:
        (me,) = g.active_agents()
        out.append(g.step({me: ActionCall("place", {"cell": cell})}))
    return out


def test_board_names_lines_and_render():
    b = Board(3, 3)
    assert b.parse("B3") == (2, 1) and b.name(2, 1) == "B3"
    assert len(b.lines()) == 8
    assert len(Board(5, 4).lines()) == 5 * 2 * 2 + 2 * 2 * 2  # rows + cols + both diagonals
    b.place("A1", "X")
    b.place("B2", "X")
    assert b.winning_cells("X") == ["C3"]
    assert b.render() == "  A B C\n1 X . .\n2 . X .\n3 . . ."
    with pytest.raises(ValueError):
        b.place("A1", "O")
    with pytest.raises(ValueError):
        Board(3, 4)


def test_x_wins_on_a_diagonal_and_mistakes_are_logged():
    g = KInARow(["Avery", "Blake"])
    steps = play(g, ["A1", "A2", "B2", "A3", "B1", "C2"])
    # move 5: X plays B1 instead of winning at C3. Then X (A1, B1, B2) threatens C1, B3 and C3,
    # and O (no win of its own) plays C2 instead of blocking.
    assert steps[4].info["missed_win"] and steps[4].info["could_win"] == ["C3"]
    assert steps[5].info["missed_block"] and steps[5].info["must_block"] == ["C1", "B3", "C3"]
    assert not g.done
    play(g, ["C3"])
    assert g.done and g.winner == "Avery" and g.scores() == {"Avery": 1.0, "Blake": 0.0}
    assert g.summary()["line"] == ["A1", "B2", "C3"]
    assert "You won with 3 in a row" in g.outcome("Avery") and "Avery won" in g.outcome("Blake")


def test_draw_and_turns():
    g = KInARow(["a", "b"])
    assert g.active_agents() == ["a"]
    play(g, ["A1", "B2", "C3", "B1", "B3", "A3", "C1", "C2", "A2"])
    assert g.done and g.winner is None and g.scores() == {"a": 0.5, "b": 0.5}


def test_observation_offers_only_empty_cells():
    g = KInARow(["Avery", "Blake"], size=5, k=4)
    play(g, ["C3"])
    obs = g.observe("Blake")
    (place,) = obs.legal_actions
    assert "C3" not in place.parameters()["cell"]["enum"] and len(place.parameters()["cell"]["enum"]) == 24
    assert place.validate({"cell": "C3"}) and place.validate({"cell": "A1"}) is None
    assert "You are O" in obs.text and "1. X C3" in obs.text
    assert "4 of their marks in a row" in g.rules("Blake") and "Avery moves first" in g.rules("Blake")
    # structured output constrains the cell to the enum
    schema = move_schema([place.to_tool()])
    assert "C3" not in str(schema) and "A1" in str(schema)


def _config(tmp_path, cfg):
    cfg["storage"]["path"] = str(tmp_path / "results")
    path = tmp_path / "config.yaml"
    path.write_text(yaml.safe_dump(cfg))
    return path


def test_baselines_end_to_end_and_report(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "baselines.yaml").read_text())
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 10, "failed": 0}
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 10, "ran": 0, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    games, steps = storage.load_games(), storage.load_steps()
    assert all(g["scores"][next(s for s, n in g["agents"].items() if n == "greedy")] >= 0.5 for g in games)
    greedy_moves = [s["info"] for s in steps if s["decisions"][s["info"]["player"]]["agent"] == "greedy"]
    assert not any(m["missed_win"] or m["missed_block"] for m in greedy_moves)
    text = report(cfg, games, steps)
    assert "## Results" in text and "## One-move mistakes" in text and "| greedy | random | 10 |" in text


def test_mock_llm_config_runs_with_notes(tmp_path):
    cfg = yaml.safe_load((EXP / "configs" / "mock_llm.yaml").read_text())
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 4, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    games = sorted(storage.load_games(), key=lambda g: g["finished_at"])
    assert all(g["debriefs"]["Casey"] == "mock note" for g in games)
    assert "Your notes from your earlier games" in games[-1]["system_prompts"]["Casey"]
    d = next(s["decisions"]["Casey"] for s in storage.load_steps() if "Casey" in s["decisions"])
    assert d["valid"] and d["action"]["name"] == "place"
    text = report(cfg, games, storage.load_steps())
    assert "## LLM reply validity" in text and "## Debrief answers" in text


def test_open_config_is_a_full_round_robin():
    cfg = yaml.safe_load((EXP / "configs" / "open_k3.yaml").read_text())
    pairs = [tuple(m) for m in cfg["matchups"]]
    assert len(pairs) == len(set(pairs)) == 8 * 7
    assert all(cfg["agents"][a]["llm"]["structured_output"] for a in cfg["agents"])
