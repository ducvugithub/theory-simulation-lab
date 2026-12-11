"""Create a model client from the `llm` block of an agent config.

Providers: anthropic (Claude API), bedrock (Claude on Amazon Bedrock),
bedrock_converse (any other model on Amazon Bedrock),
openai_compat (OpenAI, vLLM, Ollama, local Qwen), mock (free, for tests).
"""
from __future__ import annotations

from typing import Any

from enabler.llm import anthropic, bedrock_converse, mock, openai_compat  # noqa: F401  (registers the providers)
from enabler.llm.base import PROVIDERS, LLMClientBase


def create_llm(cfg: dict[str, Any]) -> LLMClientBase:
    """Build a client from a config block, e.g. {provider: anthropic, model: claude-opus-5-5}."""
    return PROVIDERS.get(cfg["provider"])(cfg)
