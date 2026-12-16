from pathlib import Path

import pytest
import yaml

from enabler import ActionCall, run_experiment
from enabler.llm.openai_compat import move_schema
from enabler.storage import JsonlStorage
from experiments.tic_tac_toe.analysis.report import report
from experiments.tic_tac_toe.registry import AGENTS, SITUATIONS
from experiments.tic_tac_toe.simulation_setup.board import Board
from experiments.tic_tac_toe.simulation_setup.game import TicTacToe

EXP = Path(__file__).parents[1] / "experiments" / "tic_tac_toe"


def play(g: TicTacToe, cells: list[str]):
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
    g = TicTacToe(["Avery", "Blake"])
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
    g = TicTacToe(["a", "b"])
    assert g.active_agents() == ["a"]
    play(g, ["A1", "B2", "C3", "B1", "B3", "A3", "C1", "C2", "A2"])
    assert g.done and g.winner is None and g.scores() == {"a": 0.5, "b": 0.5}


def test_observation_offers_only_empty_cells():
    g = TicTacToe(["Avery", "Blake"], size=5, k=4)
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
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 0, "ran": 35, "failed": 0}
    assert run_experiment(path, SITUATIONS, AGENTS) == {"skipped": 35, "ran": 0, "failed": 0}
    storage = JsonlStorage(tmp_path / "results")
    games, steps = storage.load_games(), storage.load_steps()

    def score(g, name):
        return next(g["scores"][s] for s, n in g["agents"].items() if n == name)

    vs_random = [g for g in games if set(g["agents"].values()) == {"greedy", "random"}]
    assert len(vs_random) == 10 and all(score(g, "greedy") >= 0.5 for g in vs_random)
    greedy_moves = [s["info"] for s in steps if s["decisions"][s["info"]["player"]]["agent"] == "greedy"]
    assert not any(m["missed_win"] or m["missed_block"] for m in greedy_moves)
    assert all(score(g, "perfect") >= 0.5 for g in games if "perfect" in g["agents"].values())  # never loses
    assert all(set(g["scores"].values()) == {0.5} for g in games if set(g["agents"].values()) == {"perfect", "perfect_b"})
    text = report(cfg, games, steps)
    assert "## Results" in text and "## One-move mistakes" in text and "| greedy | random | 10 |" in text
    perfect_rows = text[text.index("## Mistakes against perfect play"):].splitlines()
    assert any(r.startswith("| perfect |") and "(100%) | 0/" in r for r in perfect_rows)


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


def test_solver_values_and_best_moves():
    from experiments.tic_tac_toe.simulation_setup import solver
    b = Board(3, 3)
    assert solver.value(b, "X") == 0 and len(solver.best_moves(b, "X")) == 9  # every opening draws
    for cell, mark in (("A1", "X"), ("B1", "X"), ("A2", "O")):
        b.place(cell, mark)
    assert solver.best_moves(b, "X") == ["C1"] and solver.value(b, "X") == 1  # take the win
    b = Board(3, 3)
    for cell, mark in (("A1", "O"), ("B1", "O"), ("B2", "X")):
        b.place(cell, mark)
    assert solver.best_moves(b, "X") == ["C1"] and solver.value(b, "X") == 0  # the only block
    b = Board(3, 3)
    for cell, mark in (("A1", "X"), ("B2", "O"), ("C3", "X")):
        b.place(cell, mark)
    assert solver.move_values(b, "O")["A3"][0] == -1 and solver.value(b, "O") == 0  # a corner reply loses
    assert not solver.solvable(Board(4, 3))


def test_views():
    g = TicTacToe(["Ellis", "Casey"], view="threats")
    for p, c in (("Ellis", "B2"), ("Casey", "A1"), ("Ellis", "C1")):
        g.step({p: ActionCall("place", {"cell": c})})
    text = g.observe("Casey").text
    assert "- C1-A3: C1=X B2=X A3=." in text and "Cells where Ellis (X) would win at once: A3." in text
    assert "Cells where you (O) would win at once: none." in text
    lines = TicTacToe(["Ellis", "Casey"], view="lines").observe("Ellis").text
    assert "Every line of 3" in lines and "would win at once" not in lines
    plain = TicTacToe(["Ellis", "Casey"]).observe("Ellis").text
    assert "Every line" not in plain and g.summary()["view"] == "threats"
    with pytest.raises(ValueError):
        TicTacToe(["Ellis", "Casey"], view="other")


def test_view_and_perfect_configs():
    k3 = yaml.safe_load((EXP / "configs" / "open_k3.yaml").read_text())
    for view in ("lines", "threats"):
        cfg = yaml.safe_load((EXP / "configs" / f"open_k3_{view}.yaml").read_text())
        assert cfg["situation"]["params"]["view"] == view and cfg["matchups"] == k3["matchups"] and cfg["agents"] == k3["agents"]
    vp = yaml.safe_load((EXP / "configs" / "open_k3_vs_perfect.yaml").read_text())
    assert vp["agents"]["Robin"]["type"] == "minimax" and "max_depth" not in vp["agents"]["Robin"] and len(vp["matchups"]) == 16 and vp["repeats"] == 5
    assert all(m.count("Robin") == 1 for m in vp["matchups"]) and "debrief" not in vp


def test_alpha_beta_search_matches_exact_play_and_scales():
    import random
    from experiments.tic_tac_toe.simulation_setup import solver
    rng = random.Random(0)
    for _ in range(60):  # random 3x3 positions: the full search finds only optimal moves, with the right value
        b, mark = Board(3, 3), "X"
        for _ in range(rng.randrange(7)):
            if b.winning_line("X") or b.winning_line("O") or not b.empty():
                break
            b.place(rng.choice(b.empty()), mark)
            mark = solver.other(mark)
        if b.winning_line("X") or b.winning_line("O") or not b.empty():
            continue
        top = max(solver.search(b, mark).values())
        assert set(solver.search_best(b, mark)) <= set(solver.best_moves(b, mark))
        assert (top > solver.WIN / 2) - (top < -solver.WIN / 2) == solver.value(b, mark)
    b = Board(5, 4)  # depth-limited on a bigger board: takes a win, blocks a loss
    for cell, mark in (("A1", "X"), ("B1", "X"), ("C1", "X"), ("A5", "O"), ("B5", "O"), ("C5", "O")):
        b.place(cell, mark)
    assert solver.search_best(b, "X", max_depth=2) == ["D1"] and solver.search_best(b, "O", max_depth=2) == ["D5"]
    b = Board(5, 4)
    for cell, mark in (("A1", "X"), ("B1", "X"), ("C1", "X"), ("C3", "O")):
        b.place(cell, mark)
    assert solver.search_best(b, "O", max_depth=2) == ["D1"]  # the only block


def test_minimax_needs_a_depth_on_big_boards():
    from experiments.tic_tac_toe.simulation_setup.strategies import Minimax
    g = TicTacToe(["Ellis", "Casey"], size=5, k=4)
    full, limited = Minimax("Ellis"), Minimax("Ellis", max_depth=2)
    for a in (full, limited):
        a.setup(g.rules("Ellis"), "0")
    with pytest.raises(ValueError):
        full.act(g.observe("Ellis"))
    assert limited.act(g.observe("Ellis")).action.args["cell"] in {"B2", "C2", "D2", "B3", "C3", "D3", "B4", "C4", "D4"}


def test_k5_configs_match_k3_but_for_the_board(tmp_path):
    load = lambda n: yaml.safe_load((EXP / "configs" / f"{n}.yaml").read_text())
    for v in ("", "_lines", "_threats", "_vs_robin"):
        k3, k5 = load("open_k3" + ("_vs_perfect" if v == "_vs_robin" else v)), load("open_k5" + v)
        assert {**k3["situation"]["params"], "size": 5, "k": 4} == k5["situation"]["params"]
        assert k5["matchups"] == k3["matchups"] and k5["storage"]["path"] == f"results/5x5/open_k5{v}"
        assert {a: c for a, c in k5["agents"].items() if a != "Robin"} == {a: c for a, c in k3["agents"].items() if a != "Robin"}
    assert load("open_k5_vs_robin")["agents"]["Robin"] == {"type": "minimax", "max_depth": 4, "display_name": "Robin"}
    # a mock-model game on 5x5 with the threats view runs end to end, and the report skips the 3x3-only judge
    cfg = yaml.safe_load((EXP / "configs" / "mock_llm.yaml").read_text())
    cfg["situation"]["params"] = {"size": 5, "k": 4, "view": "threats"}
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS)["failed"] == 0
    storage = JsonlStorage(tmp_path / "results")
    assert "## Results" in report(cfg, storage.load_games(), storage.load_steps())


def test_verify_move_keeps_or_changes_and_is_counted(tmp_path):
    from enabler.llm.mock import MockClient
    from experiments.tic_tac_toe.analysis.metrics import move_counts
    from experiments.tic_tac_toe.simulation_setup.verify import VERIFY, VerifyMove
    assert "threat" not in VERIFY and "block" not in VERIFY  # no hint about the board
    g = TicTacToe(["Ellis", "Casey"], size=3, k=3)
    for cell, who in (("A1", "Ellis"), ("B2", "Casey"), ("B1", "Ellis"), ("C3", "Casey")):
        g.step({who: ActionCall("place", {"cell": cell})})
    # Ellis (X) can win at C1. First move A2 (a missed win), then the check changes it to C1.
    llm = MockClient({"replies": [{"name": "place", "args": {"cell": "A2"}}, {"name": "place", "args": {"cell": "C1"}}]})
    a = VerifyMove("Ellis", llm)
    a.setup(g.rules("Ellis"), "0")
    d = a.act(g.observe("Ellis"))
    assert d.action.args["cell"] == "C1" and d.meta["verify"]["first"]["args"]["cell"] == "A2" and d.meta["verify"]["changed"]
    step = g.step({"Ellis": d.action})
    rec = {"run_uid": "r", "info": step.info, "decisions": {"Ellis": {**d.meta}}}
    c = move_counts([rec], {"r"})[("r", "Ellis")]
    assert (c["checked"], c["changed"], c["first_mistakes"], c["fixed"], c["broke"], c["missed_wins"]) == (1, 1, 1, 1, 0, 0)
    # the config: open_k5 with every model as llm_verify, nothing else changed
    k5 = yaml.safe_load((EXP / "configs" / "open_k5.yaml").read_text())
    v = yaml.safe_load((EXP / "configs" / "open_k5_verify.yaml").read_text())
    assert all(c["type"] == "llm_verify" for c in v["agents"].values())
    assert {n: {**c, "type": "llm"} for n, c in v["agents"].items()} == k5["agents"] and v["matchups"] == k5["matchups"]
    # end to end with the mock model, and the report shows the check
    cfg = yaml.safe_load((EXP / "configs" / "mock_llm.yaml").read_text())
    cfg["agents"]["mock"]["type"] = "llm_verify"
    path = _config(tmp_path, cfg)
    assert run_experiment(path, SITUATIONS, AGENTS)["failed"] == 0
    storage = JsonlStorage(tmp_path / "results")
    assert "## Checking its own move" in report(cfg, storage.load_games(), storage.load_steps())
