"""Scripted players, for free test runs and as a sanity floor (not in the LLM tournament).

  random   any empty cell
  greedy   wins if it can, else blocks the opponent's winning cell, else takes the cell
           closest to the centre (ties at random). Looks one move ahead, never further.
  minimax  alpha-beta search (solver.py); max_depth None = perfect play, never loses (3x3);
           max_depth d = d moves ahead with an open-lines score, for bigger boards
"""
from __future__ import annotations

from enabler import AgentBase, Decision, Observation
from experiments.tic_tac_toe.simulation_setup import solver
from experiments.tic_tac_toe.simulation_setup.board import Board


class RandomPlayer(AgentBase):
    def act(self, obs: Observation) -> Decision:
        return Decision(obs.legal_actions[0].call(cell=self.rng.choice(obs.data["board"].empty())))


class Greedy(AgentBase):
    def act(self, obs: Observation) -> Decision:
        board: Board = obs.data["board"]
        win = board.winning_cells(obs.data["mark"])
        block = board.winning_cells(obs.data["opp_mark"])
        if win:
            cell = self.rng.choice(win)
        elif block:
            cell = self.rng.choice(block)
        else:
            mid = (board.size - 1) / 2

            def dist(c: str) -> float:
                r, col = board.parse(c)
                return max(abs(r - mid), abs(col - mid))

            empty = board.empty()
            best = min(dist(c) for c in empty)
            cell = self.rng.choice([c for c in empty if dist(c) == best])
        return Decision(obs.legal_actions[0].call(cell=cell))


class Minimax(AgentBase):
    """Alpha-beta search (solver.search), ties at random. max_depth None searches to the end of
    the game: perfect play, never loses (exact, so 3x3 only). max_depth d looks d moves ahead
    and judges the positions there by open lines, for bigger boards."""

    def __init__(self, agent_id: str, max_depth: int | None = None, **params) -> None:
        super().__init__(agent_id, **params)
        self.max_depth = max_depth

    def act(self, obs: Observation) -> Decision:
        board: Board = obs.data["board"]
        if self.max_depth is None and not solver.solvable(board):
            raise ValueError(f"a full search of a {board.size}x{board.size} board is too slow: set max_depth")
        return Decision(obs.legal_actions[0].call(cell=self.rng.choice(solver.search_best(board, obs.data["mark"], self.max_depth))))
