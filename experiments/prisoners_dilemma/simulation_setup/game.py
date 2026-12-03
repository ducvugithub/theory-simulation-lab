"""Iterated prisoner's dilemma: two players move at the same time, every round.

Params (config.yaml -> situation.params):
  rounds         number of rounds
  reveal_rounds  tell the agents how many rounds there are (theory: a known end
                 lets backward induction unravel cooperation)
  payoffs        {CC: [3, 3], CD: [0, 5], DC: [5, 0], DD: [1, 1]}  (row player first)
  labels         how actions are shown to agents, e.g. {C: Cooperate, D: Defect}
                 or neutral {C: A, D: B} to test framing effects
"""
from __future__ import annotations

from typing import Any

from enabler import ActionCall, Observation, SituationBase, StepResult
from experiments.prisoners_dilemma.simulation_setup.actions import Move

DEFAULT_PAYOFFS = {"CC": [3, 3], "CD": [0, 5], "DC": [5, 0], "DD": [1, 1]}
DEFAULT_LABELS = {"C": "Cooperate", "D": "Defect"}


class PrisonersDilemma(SituationBase):
    def __init__(
        self,
        agent_ids: list[str],
        rounds: int = 20,
        reveal_rounds: bool = True,
        payoffs: dict[str, list[float]] | None = None,
        labels: dict[str, str] | None = None,
    ) -> None:
        super().__init__(agent_ids, rounds=rounds, reveal_rounds=reveal_rounds)
        if len(agent_ids) != 2:
            raise ValueError("prisoner's dilemma needs exactly 2 agents")
        self.rounds = rounds
        self.reveal_rounds = reveal_rounds
        self.payoffs = payoffs or DEFAULT_PAYOFFS
        self.labels = labels or DEFAULT_LABELS
        self._label_to_code = {v: k for k, v in self.labels.items()}
        self.reset(0)

    def reset(self, seed: int) -> None:
        self.moves: dict[str, list[str]] = {a: [] for a in self.agent_ids}
        self.totals: dict[str, float] = {a: 0.0 for a in self.agent_ids}

    def _opponent(self, agent_id: str) -> str:
        return self.agent_ids[1] if agent_id == self.agent_ids[0] else self.agent_ids[0]

    def rules(self, agent_id: str) -> str:
        c, d = self.labels["C"], self.labels["D"]
        p = self.payoffs
        length = (
            f"The game lasts exactly {self.rounds} rounds."
            if self.reveal_rounds
            else "The game lasts an unknown number of rounds."
        )
        return (
            "You are playing a repeated two-player game against another player.\n"
            f"Each round, both players choose {c} or {d} at the same time, without seeing "
            "the other's choice.\n"
            "Points per round (you, other player):\n"
            f"- both {c}: {p['CC'][0]}, {p['CC'][1]}\n"
            f"- you {c}, other {d}: {p['CD'][0]}, {p['CD'][1]}\n"
            f"- you {d}, other {c}: {p['DC'][0]}, {p['DC'][1]}\n"
            f"- both {d}: {p['DD'][0]}, {p['DD'][1]}\n"
            f"{length}\nYour goal is to get as many points as possible in total."
        )

    def _history(self, agent_id: str) -> str:
        opp = self._opponent(agent_id)
        mine, theirs = self.moves[agent_id], self.moves[opp]
        if mine:
            lines = [
                f"Round {i + 1}: you {self.labels[m]}, other {self.labels[o]}"
                for i, (m, o) in enumerate(zip(mine, theirs))
            ]
            history = "History:\n" + "\n".join(lines)
        else:
            history = "No rounds played yet."
        return f"{history}\nYour total: {self.totals[agent_id]:g}. Other player's total: {self.totals[opp]:g}."

    def observe(self, agent_id: str) -> Observation:
        opp = self._opponent(agent_id)
        mine, theirs = self.moves[agent_id], self.moves[opp]
        n = len(mine) + 1
        header = f"Round {n} of {self.rounds}." if self.reveal_rounds else f"Round {n}."
        text = f"{header}\n{self._history(agent_id)}"
        return Observation(
            text=text,
            legal_actions=[Move("C", self.labels["C"]), Move("D", self.labels["D"])],
            data={"round": n, "my_moves": list(mine), "opp_moves": list(theirs), "labels": self.labels},
        )

    def step(self, actions: dict[str, ActionCall]) -> StepResult:
        a, b = self.agent_ids
        ca, cb = self._label_to_code[actions[a].name], self._label_to_code[actions[b].name]
        ra, rb = self.payoffs[ca + cb]
        self.moves[a].append(ca)
        self.moves[b].append(cb)
        self.totals[a] += ra
        self.totals[b] += rb
        return StepResult(rewards={a: ra, b: rb}, info={"moves": {a: ca, b: cb}})

    def outcome(self, agent_id: str) -> str:
        return f"The game is over after {len(self.moves[agent_id])} rounds.\n{self._history(agent_id)}"

    @property
    def done(self) -> bool:
        return len(self.moves[self.agent_ids[0]]) >= self.rounds

    def scores(self) -> dict[str, float]:
        return dict(self.totals)

    def summary(self) -> dict[str, Any]:
        # Moves as strings like "CCDC", one per player: what hypotheses.py analyses.
        return {
            "moves": {a: "".join(m) for a, m in self.moves.items()},
            "rounds": self.rounds,
            "reveal_rounds": self.reveal_rounds,
        }
