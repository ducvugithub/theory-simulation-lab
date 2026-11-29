"""Actions: what an agent can do on its turn.

Each experiment subclasses `ActionBase`. A situation creates action instances in
every observation, so their parameters can list only what is legal right now
(e.g. an enum of free board edges). LLM agents get them as tools; rule-based
agents return `ActionCall`s directly.
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass, field
from typing import Any

_TOOL_NAME = re.compile(r"^[a-zA-Z0-9_-]{1,64}$")


@dataclass
class ActionCall:
    name: str
    args: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "args": self.args}


class ActionBase:
    name: str = ""
    description: str = ""

    def parameters(self) -> dict[str, dict[str, Any]]:
        """JSON-schema properties, all required. Override for actions with arguments."""
        return {}

    def validate(self, args: dict[str, Any]) -> str | None:
        """Return an error message, or None if the arguments are legal.

        The default checks names and enums; override for game-specific checks.
        """
        props = self.parameters()
        missing, extra = set(props) - set(args), set(args) - set(props)
        if missing:
            return f"{self.name}: missing arguments {sorted(missing)}"
        if extra:
            return f"{self.name}: unknown arguments {sorted(extra)}"
        for key, schema in props.items():
            if "enum" in schema and args[key] not in schema["enum"]:
                return f"{self.name}: {key}={args[key]!r} is not one of {schema['enum']}"
        return None

    def to_tool(self) -> dict[str, Any]:
        """Provider-neutral tool definition; each enabler/llm provider adapts it."""
        if not _TOOL_NAME.match(self.name):
            raise ValueError(f"action name {self.name!r} must match {_TOOL_NAME.pattern}")
        props = self.parameters()
        return {
            "name": self.name,
            "description": self.description,
            "parameters": {
                "type": "object",
                "properties": props,
                "required": list(props),
                "additionalProperties": False,
            },
        }

    def call(self, **args: Any) -> ActionCall:
        return ActionCall(self.name, args)

    def random_call(self, rng: random.Random) -> ActionCall:
        """A random legal call; used as the fallback after invalid LLM replies.

        Works when every parameter has an enum; override otherwise.
        """
        args = {}
        for key, schema in self.parameters().items():
            if "enum" not in schema:
                raise NotImplementedError(f"{self.name}: override random_call for free-form '{key}'")
            args[key] = rng.choice(schema["enum"])
        return self.call(**args)


def validate_call(legal: list[ActionBase], call: ActionCall) -> str | None:
    for action in legal:
        if action.name == call.name:
            return action.validate(call.args)
    return f"'{call.name}' is not available now; available: {[a.name for a in legal]}"
