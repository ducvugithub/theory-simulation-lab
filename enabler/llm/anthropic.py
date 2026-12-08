"""Claude through the Anthropic SDK: the Claude API (`anthropic`) and Amazon Bedrock (`bedrock`)."""
from __future__ import annotations

from typing import Any

from enabler.llm.base import LLMClientBase, LLMResponse, register_provider
from enabler.situations.actions import ActionCall


@register_provider("anthropic")
class AnthropicClient(LLMClientBase):
    default_model = "claude-opus-5-5"

    def __init__(self, cfg: dict[str, Any]) -> None:
        self.model = cfg.get("model", self.default_model)
        self.max_tokens = cfg.get("max_tokens", 16000)
        self.effort = cfg.get("effort")
        self.thinking = cfg.get("thinking")  # e.g. {type: adaptive, display: summarized}
        self._client = self._make_client(cfg)

    def _make_client(self, cfg: dict[str, Any]) -> Any:
        import anthropic  # the SDK package, not this module

        # The SDK retries 429/5xx with exponential backoff.
        return anthropic.Anthropic(max_retries=cfg.get("max_retries", 5))

    def complete(self, system, messages, tools=None) -> LLMResponse:
        kwargs: dict[str, Any] = dict(
            model=self.model, max_tokens=self.max_tokens, system=system, messages=messages
        )
        if self.effort:
            kwargs["output_config"] = {"effort": self.effort}
        if self.thinking:
            kwargs["thinking"] = self.thinking
        if tools:
            kwargs["tools"] = [
                {"name": t["name"], "description": t["description"],
                 "input_schema": t["parameters"], "strict": True}
                for t in tools
            ]
            # Forced tool use is rejected on current models: auto + one call at most.
            kwargs["tool_choice"] = {"type": "auto", "disable_parallel_tool_use": True}
        r = self._client.messages.create(**kwargs)
        text = "".join(b.text for b in r.content if b.type == "text")
        calls = [ActionCall(b.name, dict(b.input)) for b in r.content if b.type == "tool_use"]
        thinking = "\n".join(b.thinking for b in r.content if b.type == "thinking" and b.thinking)
        return LLMResponse(text, r.model, calls, r.usage.input_tokens, r.usage.output_tokens, r.stop_reason, thinking)


@register_provider("bedrock")
class BedrockClient(AnthropicClient):
    """Claude on Amazon Bedrock. Same request shape; use an inference profile id such as
    `eu.anthropic.claude-haiku-5-5` (plain `anthropic.` ids are not on-demand).

    Config: aws_region (required), aws_profile (optional; else the default AWS credential chain),
    mantle (optional, default false: use the Bedrock Mantle endpoint instead of InvokeModel).
    """

    default_model = "eu.anthropic.claude-opus-5-5"

    def _make_client(self, cfg: dict[str, Any]) -> Any:
        from anthropic import AnthropicBedrock, AnthropicBedrockMantle

        cls = AnthropicBedrockMantle if cfg.get("mantle") else AnthropicBedrock
        return cls(
            aws_region=cfg["aws_region"],
            aws_profile=cfg.get("aws_profile"),
            max_retries=cfg.get("max_retries", 5),
        )
