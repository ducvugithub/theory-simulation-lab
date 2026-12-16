"""Tic-tac-toe, generalised to k in a row: two players take turns putting a mark on an N x N board; the first to get k
marks in a row (across, down or diagonal) wins. A full board without a line is a draw.
Everything is visible to both players.

Params (config -> situation.params):
  size   board width and height (default 3)
  k      marks in a row to win (default: size)
  view   what the player is shown each turn, besides the moves so far and the empty cells:
           grid     the board as a grid (default)
           lines    the grid, plus every line (rows, columns, diagonals) with what is in it,
                    so nobody has to read a line off the grid
           threats  the grid and lines, plus the cells where each player would win at once
                    (a hint: with it, a missed win or block is a planning error, not a reading one)

The first player of a matchup is X and moves first; give both orders in the matchups so each
model plays both sides. Score: 1 for a win, 0.5 for a draw, 0 for a loss.
Each step logs, for analysis, whether the mover could have won at once (`could_win`) and
whether the opponent threatened to win next move (`must_block`), so missed wins and missed
blocks can be counted without a solver.
"""
from __future__ import annotations

from typing import Any

from enabler import ActionCall, Observation, SituationBase, StepResult
from experiments.tic_tac_toe.simulation_setup.actions import Place
from experiments.tic_tac_toe.simulation_setup.board import Board

MARKS = ("X", "O")
VIEWS = ("grid", "lines", "threats")


class TicTacToe(SituationBase):
    def __init__(self, agent_ids: list[str], size: int = 3, k: int | None = None, view: str = "grid") -> None:
        k = size if k is None else k
        super().__init__(agent_ids, size=size, k=k, view=view)
        if len(agent_ids) != 2:
            raise ValueError("tic-tac-toe needs exactly 2 players")
        if view not in VIEWS:
            raise ValueError(f"view must be one of {VIEWS}, got {view!r}")
        self.size, self.k, self.view = size, k, view
        self.mark = dict(zip(agent_ids, MARKS))
        self.reset(0)

    def reset(self, seed: int) -> None:
        self.board = Board(self.size, self.k)
        self.moves: list[tuple[str, str]] = []  # (player, cell)
        self.turn = 0  # index into agent_ids
        self.winner: str | None = None
        self.line: list[str] | None = None

    def _other(self, agent_id: str) -> str:
        a, b = self.agent_ids
        return b if agent_id == a else a

    # --- what players see ----------------------------------------------------------

    def rules(self, agent_id: str) -> str:
        me, opp = self.mark[agent_id], self.mark[self._other(agent_id)]
        first = "You move first." if me == MARKS[0] else f"{self._other(agent_id)} moves first."
        return (
            f"You are playing a two-player board game against {self._other(agent_id)}.\n"
            f"The board has {self.size} x {self.size} cells. Columns are letters (A on the left), "
            f"rows are numbers (1 at the top), so a cell is named like B2. "
            "An empty cell is shown as '.'.\n"
            f"Players take turns. On your turn you put your mark in one empty cell. Your mark is "
            f"{me}; {self._other(agent_id)}'s mark is {opp}. {first}\n"
            f"The first player to get {self.k} of their marks in a row wins: across, down or "
            "diagonal, with no gap. If the board fills up and nobody has a row, the game is a draw.\n"
            "Win: 1 point. Draw: 0.5 points. Loss: 0 points. Your goal is to get as many points as possible."
        )

    def _history(self) -> str:
        if not self.moves:
            return "No moves yet."
        return "Moves so far: " + ", ".join(f"{i + 1}. {self.mark[p]} {cell}" for i, (p, cell) in enumerate(self.moves))

    def _lines_text(self) -> str:
        rows = [f"- {line[0]}-{line[-1]}: " + " ".join(f"{c}={self.board.get(c)}" for c in line) for line in self.board.lines()]
        return f"Every line of {self.k} (rows, columns, diagonals) and what is in it:\n" + "\n".join(rows)

    def _threats_text(self, agent_id: str) -> str:
        me, opp = self.mark[agent_id], self.mark[self._other(agent_id)]
        mine, theirs = self.board.winning_cells(me), self.board.winning_cells(opp)
        return (f"Cells where you ({me}) would win at once: {', '.join(mine) or 'none'}.\n"
                f"Cells where {self._other(agent_id)} ({opp}) would win at once: {', '.join(theirs) or 'none'}.")

    def active_agents(self) -> list[str]:
        return [self.agent_ids[self.turn]]

    def observe(self, agent_id: str) -> Observation:
        empty = self.board.empty()
        parts = [f"Move {len(self.moves) + 1}. You are {self.mark[agent_id]}; it is your turn.", self.board.render()]
        if self.view in ("lines", "threats"):
            parts.append(self._lines_text())
        if self.view == "threats":
            parts.append(self._threats_text(agent_id))
        parts += [self._history(), f"Empty cells: {', '.join(empty)}"]
        text = "\n".join(parts)
        return Observation(
            text=text,
            legal_actions=[Place(empty)],
            data={"board": self.board, "mark": self.mark[agent_id], "opp_mark": self.mark[self._other(agent_id)]},
        )

    # --- rules ---------------------------------------------------------------------

    def step(self, actions: dict[str, ActionCall]) -> StepResult:
        me = self.agent_ids[self.turn]
        cell = actions[me].args["cell"]
        could_win = self.board.winning_cells(self.mark[me])
        must_block = self.board.winning_cells(self.mark[self._other(me)])
        self.board.place(cell, self.mark[me])
        self.moves.append((me, cell))
        info: dict[str, Any] = {
            "player": me,
            "mark": self.mark[me],
            "cell": cell,
            "could_win": could_win,
            "must_block": must_block,
            "missed_win": bool(could_win) and cell not in could_win,
            # a block only matters when the mover cannot win at once
            "missed_block": not could_win and bool(must_block) and cell not in must_block,
        }
        rewards = {a: 0.0 for a in self.agent_ids}
        line = self.board.winning_line(self.mark[me])
        if line:
            self.winner, self.line = me, line
            rewards[me] = 1.0
        elif self.board.full():
            rewards = {a: 0.5 for a in self.agent_ids}
        self.turn = 1 - self.turn
        return StepResult(rewards=rewards, info=info)

    @property
    def done(self) -> bool:
        return self.winner is not None or self.board.full()

    def scores(self) -> dict[str, float]:
        if not self.done:
            return {a: 0.0 for a in self.agent_ids}
        if self.winner is None:
            return {a: 0.5 for a in self.agent_ids}
        return {a: float(a == self.winner) for a in self.agent_ids}

    def _result(self, agent_id: str) -> str:
        if self.winner is None:
            return "The game is a draw."
        who = "You" if self.winner == agent_id else self.winner
        return f"{who} won with {self.k} in a row: {', '.join(self.line or [])}."

    def outcome(self, agent_id: str) -> str:
        return f"The game is over. {self._result(agent_id)}\n{self.board.render()}\n{self._history()}"

    def summary(self) -> dict[str, Any]:
        return {
            "size": self.size,
            "k": self.k,
            "marks": dict(self.mark),
            "moves": [list(m) for m in self.moves],
            "winner": self.winner,
            "line": self.line,
            "board": self.board.render(),
            "view": self.view,
        }
