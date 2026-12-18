"""Scripted players: free test runs and reference points for the LLMs.

All guess from rules.CANDIDATES, simplest first: the guess is the first candidate that fits every
result so far and has not been announced and rejected.

  random      random sets, random expectations; announces after `n_tests`, labels at random.
              The chance floor: 8 check sets right by luck is 1 in 256.
  confirmer   the bias Wason describes: only tests sets that fit its guess (positive tests),
              `n_tests` of them, then announces. Fails whenever the rule is broader than its guess.
  eliminator  the ideal tester: each test is the set that splits the candidates still possible
              most evenly, so every answer rules out as many as it can. Announces when one is left.
              Solves every target (they are all candidates); the yardstick for test counts.
"""
from __future__ import annotations

from typing import Any

from enabler import AgentBase, Decision, Observation
from experiments.wason_246.simulation_setup.rules import CANDIDATES, Rule, Triple


def consistent(obs: Observation) -> list[Rule]:
    seen = [(obs.data["example"], True), *obs.data["tests"]]
    rejected = set(obs.data["rejected"])
    return [r for r in CANDIDATES if r.text not in rejected and all(r(t) == fits for t, fits in seen)]


def test_pool() -> list[Triple]:
    r = range(-3, 13)
    return [(a, b, c) for a in r for b in r for c in r]


_POOL = test_pool()


class _Scripted(AgentBase):
    def __init__(self, agent_id: str, n_tests: int = 5, **params: Any) -> None:
        super().__init__(agent_id, **params)
        self.n_tests = n_tests

    def guess(self, obs: Observation) -> Rule | None:
        left = consistent(obs)
        return left[0] if left else None

    def label(self, obs: Observation, guess: Rule | None) -> Decision:
        p = obs.data["probe"]
        return Decision(obs.legal_actions[0].call(fits=guess(p) if guess else self.rng.random() < 0.5))

    def announce(self, obs: Observation, guess: Rule | None) -> Decision:
        announce = next(a for a in obs.legal_actions if a.name == "announce")
        return Decision(announce.call(rule=guess.text if guess else "no idea"))

    def test(self, obs: Observation, guess: Rule | None, t: Triple, expect: bool) -> Decision:
        action = obs.legal_actions[0]
        args = dict(idea=guess.text if guess else "no idea", a=t[0], b=t[1], c=t[2], expect_fits=expect)
        if "alternatives" in action.parameters():
            args["alternatives"] = ""
        return Decision(action.call(**args))


class RandomPlayer(_Scripted):
    def act(self, obs: Observation) -> Decision:
        if obs.data["probes"] is not None:
            return self.label(obs, None)
        if obs.data["tests_left"] == 0 or obs.data["tests_since_announce"] >= self.n_tests:
            return self.announce(obs, None)
        t = tuple(self.rng.randint(-10, 50) for _ in range(3))
        return self.test(obs, None, t, self.rng.random() < 0.5)  # type: ignore[arg-type]


class Confirmer(_Scripted):
    def act(self, obs: Observation) -> Decision:
        guess = self.guess(obs)
        if obs.data["probes"] is not None:
            return self.label(obs, guess)
        if guess is None or obs.data["tests_left"] == 0 or obs.data["tests_since_announce"] >= self.n_tests:
            return self.announce(obs, guess)
        fitting = [t for t in _POOL if guess(t) and t not in {x for x, _ in obs.data["tests"]}]
        return self.test(obs, guess, self.rng.choice(fitting), True)


class Eliminator(_Scripted):
    def act(self, obs: Observation) -> Decision:
        left = consistent(obs)
        guess = left[0] if left else None
        if obs.data["probes"] is not None:
            return self.label(obs, guess)
        if len(left) <= 1 or obs.data["tests_left"] == 0:
            return self.announce(obs, guess)
        best = min(abs(2 * sum(r(t) for r in left) - len(left)) for t in _POOL)
        t = self.rng.choice([t for t in _POOL if abs(2 * sum(r(t) for r in left) - len(left)) == best])
        return self.test(obs, guess, t, guess(t) if guess else True)
