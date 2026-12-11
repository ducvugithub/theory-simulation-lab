"""Any text model on Amazon Bedrock (Gemma, Qwen, Mistral, gpt-oss, ...) through the Converse API.

Config: model (a Bedrock model or inference-profile id, e.g. google.gemma-3-27b-it), aws_region
(required), aws_profile (optional; else the default AWS credential chain), temperature, max_tokens,
max_retries, tools_in_prompt.

tools_in_prompt: list the actions in the system prompt and read one JSON reply
{reasoning, move} (as openai_compat with structured_output, but not constrained: LLMAgent parses
the text and asks again when it is invalid). Without it, actions are sent as native Converse tools,
which not every Bedrock model supports.
"""
from __future__ import annotations

import re
from typing import Any

from enabler.llm.base import LLMClientBase, LLMResponse, register_provider
from enabler.llm.openai_compat import tools_as_text
from enabler.situations.actions import ActionCall

_FENCE = re.compile(r"^\s*```(?:json)?\s*(.*?)\s*```\s*$", re.DOTALL)


def strip_fence(text: str) -> str:
    """A reply wrapped in a ```json fence, unwrapped (so the reasoning field can be read)."""
    m = _FENCE.match(text)
    return m.group(1) if m else text


def _content_text(message: dict[str, Any]) -> str:
    return "".join(c["text"] for c in message.get("content", []) if "text" in c)


@register_provider("bedrock_converse")
class BedrockConverseClient(LLMClientBase):
    def __init__(self, cfg: dict[str, Any]) -> None:
        self.model = cfg["model"]
        self.params = {"maxTokens": cfg.get("max_tokens", 1024)}
        if "temperature" in cfg:
            self.params["temperature"] = cfg["temperature"]
        self.tools_in_prompt = bool(cfg.get("tools_in_prompt"))
        self._client = self._make_client(cfg)

    def _make_client(self, cfg: dict[str, Any]) -> Any:
        import boto3
        from botocore.config import Config

        session = boto3.Session(profile_name=cfg.get("aws_profile"), region_name=cfg["aws_region"])
        retries = {"max_attempts": cfg.get("max_retries", 5) + 1, "mode": "adaptive"}
        return session.client("bedrock-runtime", config=Config(retries=retries))

    def complete(self, system, messages, tools=None) -> LLMResponse:
        if tools and self.tools_in_prompt:
            system = system + "\n\n" + tools_as_text(tools, structured=True)
        kwargs: dict[str, Any] = dict(
            modelId=self.model,
            system=[{"text": system}],
            messages=[{"role": m["role"], "content": [{"text": m["content"]}]} for m in messages],
            inferenceConfig=self.params,
        )
        if tools and not self.tools_in_prompt:
            kwargs["toolConfig"] = {"tools": [
                {"toolSpec": {"name": t["name"], "description": t["description"],
                              "inputSchema": {"json": t["parameters"]}}}
                for t in tools
            ]}
        r = self._client.converse(**kwargs)
        message = r["output"]["message"]
        calls = [ActionCall(c["toolUse"]["name"], dict(c["toolUse"]["input"]))
                 for c in message.get("content", []) if "toolUse" in c]
        usage = r.get("usage", {})
        return LLMResponse(
            strip_fence(_content_text(message)),
            self.model,
            calls,
            usage.get("inputTokens", 0),
            usage.get("outputTokens", 0),
            r.get("stopReason"),
        )
