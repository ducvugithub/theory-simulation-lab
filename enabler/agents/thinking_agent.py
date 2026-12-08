"""An LLM agent that thinks in planned steps before it moves, run as a LangGraph graph.

Every move goes through the graph:

    route -> [think steps that are due, one node each, in order] -> act -> end

- route: works out which think steps are due now (`due_steps`, defined per experiment)
  and drops last turn's turn-scoped plans when a new turn starts.
- a think step: one LLM call without tools. It sees the current observation, the plans
  so far and its question; the answer is kept as a plan, for the whole game ("game") or
  for this turn only ("turn").
- act: the normal move (LLMAgent.act), with every current plan added to the prompt.

All think calls are logged in the decision (meta["thinking"]: step, question, answer,
tokens), so the analysis can compare what a player planned with what it did. After the
game the debrief also gets the plans and asks for a short note on them.

Subclass it per experiment: fill STEPS and implement due_steps(data).
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from enabler.agents.base import Decision
from enabler.agents.llm_agent import LLMAgent
from enabler.situations import Observation


@dataclass(frozen=True)
class ThinkStep:
    question: str
    keep: str = "turn"  # "game": kept all game; "turn": dropped when the next turn starts


class _State(TypedDict):
    obs: Observation
    due: list[str]
    done: list[str]
    thinking: list[dict[str, Any]]
    decision: Decision | None


NOTE_REQUEST = (
    "Also add a short note (two or three lines) on your own strategy: your game plan, your "
    "turn plans, and what worked or did not."
)


class ThinkingLLMAgent(LLMAgent):
    STEPS: dict[str, ThinkStep] = {}
    max_words = 120

    def __init__(self, agent_id: str, **params: Any) -> None:
        super().__init__(agent_id, **params)
        self.graph = self._build_graph()

    # --- per experiment -------------------------------------------------------------

    def due_steps(self, data: dict[str, Any]) -> list[str]:
        """Names of the think steps to run before this move, in order."""
        return []

    def turn_of(self, data: dict[str, Any]) -> Any:
        return data.get("turn")

    # --- game lifecycle -------------------------------------------------------------

    def setup(self, rules: str, seed: str, notes: list[str] | None = None) -> None:
        super().setup(rules, seed, notes)
        self.plans: dict[str, dict[str, Any]] = {}   # current plans, by step name
        self.plan_log: list[dict[str, Any]] = []      # every plan this game, in order
        self._turn: Any = None

    def act(self, obs: Observation) -> Decision:
        state = self.graph.invoke({"obs": obs, "due": [], "done": [], "thinking": [], "decision": None})
        return state["decision"]

    def debrief(self, outcome: str, question: str) -> str:
        plans = "\n".join(f"- turn {p['turn']}, {p['step']}: {p['answer']}" for p in self.plan_log)
        if plans:
            question = f"{question}\n\nYour plans during this game:\n{plans}\n\n{NOTE_REQUEST}"
        return super().debrief(outcome, question)

    def has_plan(self, step: str) -> bool:
        return step in self.plans

    # --- graph ----------------------------------------------------------------------

    def _build_graph(self):
        g = StateGraph(_State)
        g.add_node("route", self._route)
        for name in self.STEPS:
            g.add_node(name, self._step_node(name))
        g.add_node("act", self._act)
        targets = {n: n for n in self.STEPS} | {"act": "act"}
        g.add_edge(START, "route")
        g.add_conditional_edges("route", self._next, targets)
        for name in self.STEPS:
            g.add_conditional_edges(name, self._next, targets)
        g.add_edge("act", END)
        return g.compile()

    def _route(self, state: _State) -> dict[str, Any]:
        data = state["obs"].data
        turn = self.turn_of(data)
        if turn != self._turn:  # new turn: forget last turn's plans
            self.plans = {k: p for k, p in self.plans.items() if p["keep"] == "game"}
            self._turn = turn
        return {"due": [s for s in self.due_steps(data) if s in self.STEPS]}

    @staticmethod
    def _next(state: _State) -> str:
        return next((s for s in state["due"] if s not in state["done"]), "act")

    def _plans_text(self) -> str:
        if not self.plans:
            return ""
        return "Your plans so far:\n" + "\n".join(f"[{k}] {p['answer']}" for k, p in self.plans.items())

    def _step_node(self, name: str):
        step = self.STEPS[name]

        def node(state: _State) -> dict[str, Any]:
            obs = state["obs"]
            prompt = "\n\n".join(p for p in [
                obs.text,
                self._plans_text(),
                f"Think step ({name}): {step.question} Answer in at most {self.max_words} words. "
                "Do not take an action yet; this is only your plan.",
            ] if p)
            resp = self.llm.complete(self.system, [{"role": "user", "content": prompt}])
            answer = resp.text.strip()
            turn = self.turn_of(obs.data)
            self.plans[name] = {"answer": answer, "keep": step.keep, "turn": turn}
            self.plan_log.append({"turn": turn, "step": name, "answer": answer})
            record = {"step": name, "question": step.question, "answer": answer, "model": resp.model,
                      "input_tokens": resp.input_tokens, "output_tokens": resp.output_tokens}
            return {"done": state["done"] + [name], "thinking": state["thinking"] + [record]}

        return node

    def _act(self, state: _State) -> dict[str, Any]:
        obs = state["obs"]
        plans = self._plans_text()
        decision = super().act(replace(obs, text=f"{obs.text}\n\n{plans}") if plans else obs)
        decision.meta["thinking"] = state["thinking"]
        return {"decision": decision}
