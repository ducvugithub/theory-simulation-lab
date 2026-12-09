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
    """One thing an agent can do. Parameters are JSON-schema properties, all required.

    Supported parameter types: string (optionally with enum), integer (bounds from
    `bounds()`), boolean, and array of enum strings (a non-empty list of choices).
    """

    name: str = ""
    description: str = ""

    def parameters(self) -> dict[str, dict[str, Any]]:
        """JSON-schema properties, all required. Override for actions with arguments."""
        return {}

    def bounds(self) -> dict[str, tuple[int, int]]:
        """Inclusive (low, high) for integer parameters. Kept out of the schema itself,
        since strict tool schemas reject minimum/maximum; checked in `validate`."""
        return {}

    def defaults(self) -> dict[str, Any]:
        """Values filled in for arguments a model leaves out (e.g. counts of 0, an empty
        message). `validate` writes them into `args` in place, so the game sees them too."""
        return {"message": ""} if "message" in self.parameters() else {}

    def validate(self, args: dict[str, Any]) -> str | None:
        """Return an error message, or None if the arguments are legal.

        The default checks names, types, enums and bounds; override for game rules.
        """
        props = self.parameters()
        for key, value in self.defaults().items():
            args.setdefault(key, value)
        missing, extra = set(props) - set(args), set(args) - set(props)
        if missing:
            return f"{self.name}: missing arguments {sorted(missing)}"
        if extra:
            return f"{self.name}: unknown arguments {sorted(extra)}"
        bounds = self.bounds()
        for key, schema in props.items():
            error = _check(key, schema, args[key], bounds.get(key))
            if error:
                return f"{self.name}: {error}"
        return None

    def to_tool(self) -> dict[str, Any]:
        """Provider-neutral tool definition; each enabler/llm provider adapts it."""
        if not _TOOL_NAME.match(self.name):
            raise ValueError(f"action name {self.name!r} must match {_TOOL_NAME.pattern}")
        props = {k: dict(v) for k, v in self.parameters().items()}
        for key, (lo, hi) in self.bounds().items():
            note = f"Whole number from {lo} to {hi}."
            props[key]["description"] = f"{props[key].get('description', '')} {note}".strip()
            props[key]["minimum"], props[key]["maximum"] = lo, hi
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
        """A random call; used as the fallback after invalid LLM replies. Override when
        the parameters must also satisfy game rules beyond `validate`'s defaults."""
        bounds = self.bounds()
        args = {}
        for key, schema in self.parameters().items():
            kind = schema.get("type")
            if "enum" in schema:
                args[key] = rng.choice(schema["enum"])
            elif kind == "integer":
                lo, hi = bounds.get(key, (0, 0))
                args[key] = rng.randint(lo, hi)
            elif kind == "array":
                options = schema["items"]["enum"]
                args[key] = rng.sample(options, rng.randint(1, len(options)))
            elif kind == "boolean":
                args[key] = rng.random() < 0.5
            else:
                args[key] = ""
        return self.call(**args)


def _check(key: str, schema: dict[str, Any], value: Any, bound: tuple[int, int] | None) -> str | None:
    kind = schema.get("type")
    if kind == "integer":
        if not isinstance(value, int) or isinstance(value, bool):
            return f"{key} must be a whole number, got {value!r}"
        if bound and not bound[0] <= value <= bound[1]:
            return f"{key}={value} is not between {bound[0]} and {bound[1]}"
    elif kind == "boolean" and not isinstance(value, bool):
        return f"{key} must be true or false, got {value!r}"
    elif kind == "string" and not isinstance(value, str):
        return f"{key} must be text, got {value!r}"
    elif kind == "array":
        options = schema["items"]["enum"]
        if not isinstance(value, list) or not value:
            return f"{key} must be a non-empty list"
        bad = [v for v in value if v not in options]
        if bad:
            return f"{key}: {bad} not in {options}"
        if len(set(value)) != len(value):
            return f"{key} has repeats"
    if "enum" in schema and value not in schema["enum"]:
        return f"{key}={value!r} is not one of {schema['enum']}"
    return None


def validate_call(legal: list[ActionBase], call: ActionCall) -> str | None:
    for action in legal:
        if action.name == call.name:
            return action.validate(call.args)
    return f"'{call.name}' is not available now; available: {[a.name for a in legal]}"
