"""OpenAI and any OpenAI-compatible server (vLLM, Ollama, local Qwen)."""
from __future__ import annotations

import json
import os
from typing import Any

from enabler.llm.base import LLMClientBase, LLMResponse, register_provider
from enabler.situations.actions import ActionCall


def _arg_text(name: str, schema: dict[str, Any]) -> str:
    kind = schema.get("type", "value")
    if schema.get("enum"):
        kind = "one of " + ", ".join(json.dumps(v) for v in schema["enum"])
    elif kind == "array" and (schema.get("items") or {}).get("enum"):
        kind = "a list, from " + ", ".join(json.dumps(v) for v in schema["items"]["enum"])
    desc = schema.get("description")
    return f'"{name}": {kind}' + (f" ({desc})" if desc else "")


def _example(schema: dict[str, Any]) -> str:
    """A placeholder showing the format only (a real value could mislead, e.g. counts of 0)."""
    if schema.get("enum"):
        return json.dumps(schema["enum"][0])
    kind = schema.get("type")
    if kind == "array":
        items = schema.get("items") or {}
        return f"[{json.dumps(items['enum'][0])}]" if items.get("enum") else "[]"
    # free text: an empty string (a placeholder like "<text>" gets copied into the message)
    return {"integer": "<number>", "number": "<number>", "boolean": "true|false"}.get(kind, '""')


def move_schema(tools: list[dict[str, Any]], max_reasoning_chars: int | None = None, reasoning: bool = True) -> dict[str, Any]:
    """JSON schema of one reply: a short reasoning, then exactly one of the available moves with
    allowed values only. Used for constrained decoding, so the reply always parses.
    reasoning=False: the move only (answer without a reason first)."""
    moves = [
        {
            "type": "object",
            "properties": {"action": {"type": "string", "enum": [t["name"]]}, "args": t["parameters"]},
            "required": ["action", "args"],
            "additionalProperties": False,
        }
        for t in tools
    ]
    if not reasoning:
        return {"type": "object", "properties": {"move": {"anyOf": moves}}, "required": ["move"], "additionalProperties": False}
    field: dict[str, Any] = {"type": "string"}
    if max_reasoning_chars:  # stops runaway replies (a model looping inside the string)
        field["maxLength"] = max_reasoning_chars
    return {
        "type": "object",
        "properties": {"reasoning": field, "move": {"anyOf": moves}},
        "required": ["reasoning", "move"],
        "additionalProperties": False,
    }


def tools_as_text(tools: list[dict[str, Any]], structured: bool = False, reasoning: bool = True) -> str:
    """The actions as text, with the allowed values and an example reply for each."""
    lines = ["Actions you can take now (use these names and values exactly):"]
    for t in tools:
        props = (t.get("parameters") or {}).get("properties") or {}
        lines.append(f'- {t["name"]}: {t.get("description", "")}')
        for k, v in props.items():
            lines.append(f"    {_arg_text(k, v)}")
        args = ", ".join(f'"{k}": {_example(v)}' for k, v in props.items())
        example = f'{{"action": "{t["name"]}", "args": {{{args}}}}}'
        lines.append(f"    e.g. {example}")
    if structured and not reasoning:
        lines.append('Reply with one JSON object: {"move": {"action": "<name>", "args": {...}}}')
    elif structured:
        lines.append('Reply with one JSON object: {"reasoning": "<your reasoning in one or two sentences>", '
                     '"move": {"action": "<name>", "args": {...}}}')
    else:
        lines.append('Think briefly, then end your reply with exactly one JSON object on its own line: '
                     '{"action": "<name>", "args": {...}}')
    return "\n".join(lines)


@register_provider("openai_compat")
class OpenAICompatClient(LLMClientBase):
    def __init__(self, cfg: dict[str, Any]) -> None:
        from openai import OpenAI

        self.model = cfg["model"]
        api_key = os.environ.get(cfg.get("api_key_env", "OPENAI_API_KEY"), "EMPTY")
        self._client = OpenAI(
            base_url=cfg.get("base_url"), api_key=api_key, max_retries=cfg.get("max_retries", 5)
        )
        self.params = {k: cfg[k] for k in ("temperature", "max_tokens", "seed") if k in cfg}
        # tools_in_prompt: list the actions in the system prompt and ask for a JSON reply,
        # instead of native tool calls. Same interface for every open model, no vLLM tool parser
        # needed; LLMAgent reads the reply with parse_text_call.
        self.tools_in_prompt = bool(cfg.get("tools_in_prompt"))
        # structured_output (with tools_in_prompt): the server constrains decoding to move_schema
        # (vLLM structured outputs), so every reply is valid JSON with allowed names and values.
        self.structured_output = bool(cfg.get("structured_output"))
        self.max_reasoning_chars = cfg.get("max_reasoning_chars")
        # reasoning (default true): false drops the reasoning field, so the structured reply is the
        # move only (an answer not shaped by writing a reason first).
        self.reasoning = bool(cfg.get("reasoning", True))
        # thinking (Qwen 3 / 3.5 on vLLM with --reasoning-parser): the model may think before its
        # reply on the steps the situation marks as key (obs.data["think"]); other steps stay fast.
        # thinking_max_tokens replaces max_tokens on those steps (thinking plus the reply).
        self.thinking = bool(cfg.get("thinking"))
        self.thinking_max_tokens = cfg.get("thinking_max_tokens", 8192)
        # thinking_sampling: sampling used on thinking steps only (Qwen 3.5 card, thinking mode:
        # temperature 1.0, top_p 0.95, top_k 20, presence_penalty 1.5, against endless loops).
        # top_k and min_p are vLLM extras, sent in extra_body.
        self.thinking_sampling = dict(cfg.get("thinking_sampling") or {})

    def complete(self, system, messages, tools=None, think: bool = False) -> LLMResponse:
        resp = self._complete(system, messages, tools, think)
        if think and not resp.text and resp.stop_reason == "length":
            # Thinking ran out of tokens before any reply: cut it off there and make the model
            # decide from it. Its unfinished thinking goes back to it as its own message, then a
            # "time is up" turn, answered without further thinking. Flagged, since how often a
            # model cannot finish its thinking is itself a result.
            cut = [
                *messages,
                {"role": "assistant", "content": "My thinking so far (unfinished):\n" + resp.thinking.strip()},
                {"role": "user", "content": "Time is up. Decide now, based on your thinking above, in the format asked for."},
            ]
            final = self._complete(system, cut, tools, False)
            final.thinking, final.thinking_overflow = resp.thinking, True
            final.input_tokens += resp.input_tokens
            final.output_tokens += resp.output_tokens
            return final
        return resp

    def _complete(self, system, messages, tools, think: bool) -> LLMResponse:
        kwargs: dict[str, Any] = dict(self.params)
        if self.thinking:  # the server default may be off; say it per request either way
            kwargs["extra_body"] = {"chat_template_kwargs": {"enable_thinking": bool(think)}}
            if think:
                kwargs["max_tokens"] = self.thinking_max_tokens
                for k, v in self.thinking_sampling.items():
                    if k in ("top_k", "min_p", "repetition_penalty"):
                        kwargs["extra_body"][k] = v
                    else:
                        kwargs[k] = v
        if tools and self.tools_in_prompt:
            system = system + "\n\n" + tools_as_text(tools, self.structured_output, self.reasoning)
            if self.structured_output:
                kwargs["response_format"] = {
                    "type": "json_schema",
                    "json_schema": {"name": "move", "schema": move_schema(tools, self.max_reasoning_chars, self.reasoning), "strict": True},
                }
        elif tools:
            kwargs["tools"] = [{"type": "function", "function": t} for t in tools]
        r = self._client.chat.completions.create(
            model=self.model, messages=[{"role": "system", "content": system}, *messages], **kwargs
        )
        choice = r.choices[0]
        calls = []
        for tc in choice.message.tool_calls or []:
            try:
                calls.append(ActionCall(tc.function.name, json.loads(tc.function.arguments or "{}")))
            except json.JSONDecodeError:
                calls.append(ActionCall(tc.function.name, {"_unparsed": tc.function.arguments}))
        usage = r.usage
        extra = choice.message.model_extra or {}
        thought = extra.get("reasoning_content") or extra.get("reasoning") or ""
        text = choice.message.content or ""
        if not text and thought and not think:  # a parser that took a plain reply for thinking
            text, thought = thought, ""
        return LLMResponse(
            text,
            r.model,
            calls,
            usage.prompt_tokens if usage else 0,
            usage.completion_tokens if usage else 0,
            choice.finish_reason,
            thinking=thought,
        )
