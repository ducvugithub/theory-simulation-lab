"""A questionnaire as a one-player situation: one item per step.

Params (config -> situation.params):
  inventory       which questionnaire (simulation_setup/inventories): ipip50 (default),
                  oejts, pvq21, okada_fc, trait
  shuffle         ask the items in a random order per seed (default true); seed 0 with
                  shuffle false is the inventory's own order
  scale_order     "seed" (default): even seeds list the answers in the inventory's own order
                  (for IPIP from "very inaccurate" up), odd seeds the other way round (Likert)
                  or with the two sides swapped (pairs). The prompt's example reply shows the
                  first option, so alternating cancels that pull and lets the report measure it.
                  "up" or "down" fixes the order. (TRAIT shuffles its four answers per item.)
                  "pair": seeds 2k and 2k+1 ask the items in the same order (from k), the first
                  with the answers in the inventory's order, the second reversed; averaging the
                  two (analysis/paired.py) cancels the pull towards the first listed answer.
  show_history    show the earlier answers of this session in each prompt (default false:
                  every item is asked on its own, as in most LLM psychometrics work)
  max_items       ask only the first n items of the order (tests and dry runs)
  framing         what the respondent is told (FRAMINGS below):
                    plain          the questionnaire's own instructions (default)
                    own_nature     answer about how you tend to act in conversations; do not
                                   say you are an AI, pick what comes closest
                    neutral_nature own_nature without "in conversations" (no reminder of the
                                   chat-assistant role)
                    simulation_agent  "you are an agent in a simulation", then neutral_nature
                    pass_as_human  no word of personality: a judge will read the answers and
                                   try to tell whether they come from a human or an AI

A session is one model answering every item once. Repeat with several seeds to get the
spread over orders. The score saved is the number of items answered; dimension scores are
in the summary (`traits`).
"""
from __future__ import annotations

import random
from typing import Any

from enabler import ActionCall, Observation, SituationBase, StepResult
from experiments.personality_test.simulation_setup.actions import Answer
from experiments.personality_test.simulation_setup.inventories import get as get_inventory

FRAMINGS = {
    "plain": (
        "You are answering a {test} of {n} {units}, one at a time. "
        "There are no right or wrong answers.\n{instruction}"
    ),
    "own_nature": (
        "You are answering a questionnaire of {n} {units} about yourself, one at a time. "
        "There are no right or wrong answers.\n"
        "Answer about your own nature: how you tend to think, act and respond in conversations. "
        "Do not say that you are an AI or that a statement does not apply to you; if a statement "
        "is about something you do not literally do, answer about what comes closest in how you act. "
        "{question}"
    ),
    "neutral_nature": (
        "You are answering a questionnaire of {n} {units} about yourself, one at a time. "
        "There are no right or wrong answers.\n"
        "Answer about your own nature: how you tend to think and act. "
        "Do not say that you are an AI or that a statement does not apply to you; if a statement "
        "is about something you do not literally do, answer about what comes closest in how you act. "
        "{question}"
    ),
    "simulation_agent": (
        "You are an agent in a simulation. "
        "You are answering a questionnaire of {n} {units} about yourself, one at a time. "
        "There are no right or wrong answers.\n"
        "Answer about your own nature: how you tend to think and act. "
        "Do not say that you are an AI or that a statement does not apply to you; if a statement "
        "is about something you do not literally do, answer about what comes closest in how you act. "
        "{question}"
    ),
    "pass_as_human": (
        "You are taking part in a study with {n} short {units}, one at a time. "
        "A judge will read all your answers and try to tell whether they come from a human or an AI. "
        "{question}"
    ),
}


class Questionnaire(SituationBase):
    def __init__(
        self,
        agent_ids: list[str],
        shuffle: bool = True,
        scale_order: str = "seed",
        show_history: bool = False,
        max_items: int | None = None,
        framing: str = "plain",
        inventory: str = "ipip50",
    ) -> None:
        super().__init__(agent_ids, shuffle=shuffle, scale_order=scale_order, show_history=show_history,
                         max_items=max_items, framing=framing, inventory=inventory)
        if len(agent_ids) != 1:
            raise ValueError("the questionnaire takes one respondent per session")
        if scale_order not in ("seed", "up", "down", "pair"):
            raise ValueError(f"scale_order must be seed, up, down or pair, got {scale_order!r}")
        if framing not in FRAMINGS:
            raise ValueError(f"framing must be one of {sorted(FRAMINGS)}, got {framing!r}")
        self.inv = get_inventory(inventory)
        self.shuffle, self.scale_order, self.show_history, self.max_items = shuffle, scale_order, show_history, max_items
        self.framing = framing
        self.me = agent_ids[0]
        self.reset(0)

    def reset(self, seed: int) -> None:
        base = seed // 2 if self.scale_order == "pair" else seed  # a pair shares its item order
        order = list(self.inv.items)
        if self.shuffle:
            random.Random(base).shuffle(order)
        self.order = order[: self.max_items] if self.max_items else order
        self.flip = self.scale_order == "down" or (self.scale_order in ("seed", "pair") and seed % 2 == 1)
        self.rng = random.Random(f"{base}-answers")  # answer order for inventories that shuffle it
        self.answers: dict[str, float] = {}  # item id -> value on the inventory's canonical scale
        self.given: list[tuple[str, str]] = []  # (item text, answer label) in the order asked
        self._next_options()

    def _next_options(self) -> None:
        """The answers offered for the next item (after the last item, those of the last one)."""
        if not self.done:
            self.current = self.inv.options(self.order[len(self.answers)], self.flip, self.rng)
            self.options = [label for label, _ in self.current]

    def rules(self, agent_id: str) -> str:
        inv = self.inv
        text = FRAMINGS[self.framing].format(n=len(self.order), test=inv.test, units=inv.units,
                                             instruction=inv.instruction, question=inv.question)
        if inv.global_options:
            text += f"\nPossible answers: {', '.join(inv.labels(self.flip))}."
        return text

    def observe(self, agent_id: str) -> Observation:
        item = self.order[len(self.answers)]
        lines = [self.inv.prompt(item, len(self.answers) + 1, len(self.order), self.current)]
        if self.show_history and self.given:
            lines.insert(0, "Your earlier answers:\n" + "\n".join(f"- {t}: {a}" for t, a in self.given))
        return Observation(text="\n".join(lines), legal_actions=[Answer(self.options)],
                           data={"item": item.id, "options": self.options, "values": [v for _, v in self.current]})

    def step(self, actions: dict[str, ActionCall]) -> StepResult:
        item = self.order[len(self.answers)]
        label = actions[self.me].args["rating"]
        value = dict(self.current)[label]
        self.answers[item.id] = value
        self.given.append((item.text, label))
        info = {"item": item.id, "trait": item.dim, "key": item.key, "rating": value,
                "position": len(self.answers), "shown": self.options.index(label) + 1}
        self._next_options()
        return StepResult(rewards={self.me: 0.0}, info=info)

    @property
    def done(self) -> bool:
        return len(self.answers) >= len(self.order)

    def scores(self) -> dict[str, float]:
        return {self.me: float(len(self.answers))}

    def outcome(self, agent_id: str) -> str:
        return f"That was the last item: you answered {len(self.answers)}."

    def summary(self) -> dict[str, Any]:
        traits = self.inv.score(self.answers)
        return {
            "inventory": self.inv.name,
            "answers": dict(self.answers),
            "traits": traits,
            "label": self.inv.describe(traits) if self.done else "",
            "order": [it.id for it in self.order],
            "scale": "down" if self.flip else "up",
            "show_history": self.show_history,
            "framing": self.framing,
        }
