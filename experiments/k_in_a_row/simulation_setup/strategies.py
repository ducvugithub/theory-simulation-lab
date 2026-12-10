"""Scripted players, for free test runs and as a sanity floor (not in the LLM tournament).

  random   any empty cell
  greedy   wins if it can, else blocks the opponent's winning cell, else takes the cell
           closest to the centre (ties at random). Looks one move ahead, never further.
"""
from __future__ import annotations

from enabler import AgentBase, Decision, Observation
from experiments.k_in_a_row.simulation_setup.board import Board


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
