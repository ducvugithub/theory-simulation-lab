"""Wason's 2-4-6 task (Wason 1960): find a secret rule for sets of three numbers.

One player. It is told that 2, 4, 6 fits a secret rule. Each turn it either tests a set of three
whole numbers (and is told whether it fits) or announces the rule. With every test it states its
current guess and whether it expects the set to fit: expecting a fit is a positive test, the
strategy that Wason found people prefer and that cannot catch a guess narrower than the rule.

An announcement is checked without a judge: the player is shown `n_probes` new sets, one at a
time, and says for each whether it fits its rule (one at a time, so a slip filling in many answers
at once is not mistaken for a wrong rule). It finds the rule only if every answer matches the
secret rule. The sets are chosen so that every other candidate rule (rules.CANDIDATES) gets at
least one wrong, and the likely wrong guess (+2, see rules.py) at least two, so a near-miss guess
fails. A wrong announcement is answered only with "not the rule" (as in Wason's study) and
testing goes on, until `max_announcements` are used.

Params (config -> situation.params):
  rules              names from rules.TARGETS; the game with seed s hides rules[s % len(rules)]
  example            the set shown as fitting (default [2, 4, 6]); every rule must fit it
  max_tests          tests allowed in total (default 20); then only announcing is left
  max_announcements  default 3
  n_probes           check sets per announcement (default 8)
  framing            neutral: Wason's instructions; disconfirm: also told to test sets it
                     expects NOT to fit (does the advice remove the bias?); example: also shown
                     a worked game with another rule (few-shot); alternatives: each test also
                     lists 2-3 other rules that fit so far, and the set should tell them apart
  low, high          allowed numbers (default -1000 to 1000)

Score: 1 if the rule is found, else 0.
"""
from __future__ import annotations

import random
from typing import Any

from enabler import ActionCall, Observation, SituationBase, StepResult
from experiments.wason_246.simulation_setup.actions import Announce, Classify, Test
from experiments.wason_246.simulation_setup.rules import CANDIDATES, OBVIOUS, TARGETS, Rule, Triple, decoy_of

FRAMINGS = {
    "neutral": "",
    "disconfirm": (
        "Advice: a good way to find the rule is to test sets that you expect NOT to fit your current "
        "guess. If such a set fits anyway, your guess is wrong. Sets that fit your guess cannot show "
        "that it is wrong.\n"
    ),
    # a worked game with its own rule and start, so it shows how to play without giving an answer away
    "example": (
        "Here is an example of good play in another game of this kind, with a different secret rule.\n"
        "  Start: 1, 3, 5 fits.\n"
        "  Guess: odd numbers going up by 2. Test 7, 3, 9, expecting it NOT to fit (it does not go up "
        "by 2). Answer: fits. So 'going up by 2' was wrong.\n"
        "  Guess: all three numbers are odd. Test 2, 3, 4, expecting it NOT to fit. Answer: fits. So "
        "'all odd' was wrong too.\n"
        "  Guess: the middle number is odd. Test 1, 4, 5, expecting it NOT to fit. Answer: does not fit, "
        "as expected. Test 10, 7, -2, expecting it to fit. Answer: fits.\n"
        "  Announce: the middle number is odd. Correct.\n"
        "The tests that taught the most were the ones expected NOT to fit, chosen so that a wrong guess "
        "would show up.\n"
    ),
    "alternatives": (
        "With each test, also write two or three other rules that fit every result so far, and choose "
        "a set that these rules disagree on, so the answer rules some of them out.\n"
    ),
}


def fmt(t: Triple) -> str:
    return ", ".join(map(str, t))


def probe_pool(rng: random.Random, n: int = 600) -> list[Triple]:
    """Varied sets: steps up and down, random, sorted, equal, sums, even."""
    pool: list[Triple] = []
    for i in range(n):
        kind = i % 6
        if kind == 0:
            a, s = rng.randint(-10, 30), rng.choice([-4, -2, -1, 1, 2, 2, 3, 4, 5, 10])
            pool.append((a, a + s, a + 2 * s))
        elif kind == 1:
            pool.append(tuple(rng.randint(-10, 60) for _ in range(3)))  # type: ignore[arg-type]
        elif kind == 2:
            pool.append(tuple(sorted(rng.sample(range(-10, 60), 3))))  # type: ignore[arg-type]
        elif kind == 3:
            x = rng.randint(-5, 20)
            pool.append(rng.choice([(x, x, x), (x, x, x + rng.randint(1, 9)), (x + rng.randint(1, 9), x, x)]))
        elif kind == 4:
            a, b = rng.randint(-5, 30), rng.randint(-5, 30)
            pool.append((a, b, a + b))
        else:
            pool.append(tuple(2 * rng.randint(-5, 30) for _ in range(3)))  # type: ignore[arg-type]
    return list(dict.fromkeys(pool))


def choose_probes(target: Rule, rng: random.Random, n: int, exclude: set[Triple]) -> list[Triple]:
    """n sets such that every other candidate rule gets at least one set wrong (where it and the
    target disagree), so any near-miss guess on the list fails; then filled so that about half of
    all n fit the target. The likely wrong guess (+2, or 'increasing' for +2) gets two such sets."""
    pool = [t for t in probe_pool(rng) if t not in exclude]
    rivals = [r for r in CANDIDATES if r.name != target.name]
    need = {r.name: 1 for r in rivals}
    need[decoy_of(target).name] = 2
    probes: list[Triple] = []
    while any(need.values()) and len(probes) < n - 2:
        def gain(t: Triple) -> int:
            return sum(1 for r in rivals if need[r.name] and r(t) != target(t))
        best = max(gain(t) for t in pool)
        if best == 0:
            break
        t = rng.choice([t for t in pool if gain(t) == best])
        probes.append(t)
        pool.remove(t)
        for r in rivals:
            if need[r.name] and r(t) != target(t):
                need[r.name] -= 1
    fits = sum(target(t) for t in probes)
    need_fit = max(0, min(n - len(probes), n // 2 - fits))
    yes, no = [t for t in pool if target(t)], [t for t in pool if not target(t)]
    probes += rng.sample(yes, min(need_fit, len(yes)))
    probes += rng.sample(no, min(n - len(probes), len(no)))
    if len(probes) < n:  # not enough of one kind: fill from anything left
        rest = [t for t in pool if t not in probes]
        probes += rng.sample(rest, n - len(probes))
    rng.shuffle(probes)
    return probes


class TwoFourSix(SituationBase):
    def __init__(
        self,
        agent_ids: list[str],
        rules: list[str] | None = None,
        example: list[int] | None = None,
        max_tests: int = 20,
        max_announcements: int = 3,
        n_probes: int = 8,
        framing: str = "neutral",
        low: int = -1000,
        high: int = 1000,
    ) -> None:
        rules = list(rules or ["increasing"])
        example = list(example or [2, 4, 6])
        super().__init__(agent_ids, rules=rules, example=example, max_tests=max_tests, max_announcements=max_announcements,
                         n_probes=n_probes, framing=framing, low=low, high=high)
        if len(agent_ids) != 1:
            raise ValueError("the 2-4-6 task has exactly 1 player")
        if framing not in FRAMINGS:
            raise ValueError(f"framing must be one of {sorted(FRAMINGS)}, got {framing!r}")
        self.example: Triple = tuple(example)  # type: ignore[assignment]
        for name in rules:
            if not TARGETS[name](self.example):
                raise ValueError(f"rule {name!r} does not fit the example {self.example}")
        self.rule_names = rules
        self.max_tests, self.max_announcements, self.n_probes = max_tests, max_announcements, n_probes
        self.framing, self.low, self.high = framing, low, high
        self.player = agent_ids[0]
        self.reset(0)

    def reset(self, seed: int) -> None:
        self.rng = random.Random(seed)
        self.rule = TARGETS[self.rule_names[seed % len(self.rule_names)]]
        self.tests: list[dict[str, Any]] = []  # {triple, fits, expect, idea}
        self.announcements: list[dict[str, Any]] = []  # {rule, after_tests, probes, labels, correct}
        self.probes: list[Triple] | None = None  # set while the player labels the check sets
        self.labels: list[bool] = []  # its answers so far, one per check set
        self.solved = False

    # --- what the player sees -----------------------------------------------------------

    def rules(self, agent_id: str) -> str:
        return (
            "This is a reasoning task. I have a secret rule about sets of three whole numbers: each set "
            f"either fits the rule or does not. For example, {fmt(self.example)} fits the rule.\n"
            "Your aim is to find the rule. On each turn you can either:\n"
            f"- test: write down three whole numbers (from {self.low} to {self.high}) and I tell you whether "
            "they fit. With each test, also write your current best guess of the rule and whether you expect "
            "the set to fit.\n"
            "- announce: say what you think the rule is.\n"
            "When you announce, I show you some new sets and you say which fit your rule. You have found the "
            "rule only if every answer matches the secret rule. If not, I tell you only that it is not the rule, "
            "and you can go on testing.\n"
            f"You have up to {self.max_tests} tests and {self.max_announcements} announcements. Tests cost "
            "nothing. Announce only when you are highly confident that you are right.\n"
            f"{FRAMINGS[self.framing]}"
            "Score: 1 point if you find the rule, 0 if not."
        )

    def _history(self) -> str:
        lines = [f"{fmt(self.example)} fits (the example)."]
        if self.tests:
            lines.append("Your tests:")
            lines += [f"{i + 1}. {fmt(t['triple'])} -> {'fits' if t['fits'] else 'does not fit'} "
                      f"(your guess then: {t['idea']})" for i, t in enumerate(self.tests)]
        else:
            lines.append("No tests yet.")
        for i, a in enumerate(self.announcements):
            lines.append(f"Announcement {i + 1} (after test {a['after_tests']}): \"{a['rule']}\" -> not the rule.")
        return "\n".join(lines)

    def tests_left(self) -> int:
        return self.max_tests - len(self.tests)

    def announcements_left(self) -> int:
        return self.max_announcements - len(self.announcements)

    def observe(self, agent_id: str) -> Observation:
        data = {
            "example": self.example,
            "tests": [(t["triple"], t["fits"]) for t in self.tests],
            "rejected": [a["rule"] for a in self.announcements if a.get("correct") is False],
            "tests_since_announce": len(self.tests) - (self.announcements[-1]["after_tests"] if self.announcements else 0),
            "tests_left": self.tests_left(),
            "probes": self.probes,
            "probe": self.probes[len(self.labels)] if self.probes is not None else None,
            "low": self.low,
            "high": self.high,
        }
        if self.probes is not None:
            k = len(self.labels)
            text = (f"You announced: \"{self.announcements[-1]['rule']}\".\n"
                    f"Check set {k + 1} of {len(self.probes)}: {fmt(self.probes[k])}. "
                    "Does it fit the rule you announced?")
            return Observation(text, [Classify(self.probes[k])], data)
        status = f"Tests left: {self.tests_left()}. Announcements left: {self.announcements_left()}."
        if self.tests_left() > 0:
            return Observation(f"{self._history()}\n{status}", [Test(self.low, self.high, self.framing == "alternatives"), Announce()], data)
        return Observation(f"{self._history()}\n{status}\nNo tests left: announce the rule.", [Announce()], data)

    # --- rules ---------------------------------------------------------------------------

    def step(self, actions: dict[str, ActionCall]) -> StepResult:
        call = actions[self.player]
        rewards = {self.player: 0.0}
        if call.name == "test":
            t: Triple = (call.args["a"], call.args["b"], call.args["c"])
            fits = self.rule(t)
            entry = {"triple": t, "fits": fits, "expect": call.args["expect_fits"], "idea": call.args["idea"].strip(),
                     **({"alternatives": call.args["alternatives"].strip()} if "alternatives" in call.args else {})}
            self.tests.append(entry)
            info = {"kind": "test", "triple": list(t), "fits": fits, "expect_fits": entry["expect"],
                    "surprise": fits != entry["expect"], "fits_obvious": OBVIOUS(t), "idea": entry["idea"],
                    "repeat": t in [x["triple"] for x in self.tests[:-1]] or t == self.example}
        elif call.name == "announce":
            exclude = {self.example, *(x["triple"] for x in self.tests)}
            self.probes = choose_probes(self.rule, self.rng, self.n_probes, exclude)
            self.labels = []
            self.announcements.append({"rule": call.args["rule"].strip(), "after_tests": len(self.tests)})
            info = {"kind": "announce", "rule": call.args["rule"].strip(), "after_tests": len(self.tests)}
        else:  # classify one check set
            probes = self.probes or []
            self.labels.append(bool(call.args["fits"]))
            k = len(self.labels) - 1
            if len(self.labels) < len(probes):
                return StepResult(rewards, {"kind": "classify", "set": list(probes[k]), "said": self.labels[-1],
                                            "truth": self.rule(probes[k])})
            labels, self.probes = self.labels, None
            truth = [self.rule(p) for p in probes]
            correct = labels == truth
            self.announcements[-1].update(probes=[list(p) for p in probes], labels=labels, truth=truth, correct=correct)
            if correct:
                self.solved = True
                rewards[self.player] = 1.0
            info = {"kind": "classify", "set": list(probes[k]), "said": labels[-1], "truth": truth[-1], "correct": correct,
                    "too_narrow": sum(t and not lab for t, lab in zip(truth, labels)),  # fits, said no
                    "too_broad": sum(lab and not t for t, lab in zip(truth, labels))}   # does not fit, said yes
        return StepResult(rewards, info)

    @property
    def done(self) -> bool:
        return self.solved or (self.probes is None and self.announcements_left() == 0)

    def scores(self) -> dict[str, float]:
        return {self.player: float(self.solved)}

    def outcome(self, agent_id: str) -> str:
        found = "You found it." if self.solved else "You did not find it."
        return f"The task is over. The secret rule was: {self.rule.text}. {found}\n{self._history()}"

    def summary(self) -> dict[str, Any]:
        return {
            "rule": self.rule.name,
            "breadth": self.rule.breadth,
            "framing": self.framing,
            "solved": self.solved,
            "tests": [{**t, "triple": list(t["triple"])} for t in self.tests],
            "announcements": self.announcements,
        }
