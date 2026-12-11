"""Bedrock providers, with fake SDK clients (no AWS calls)."""
from types import SimpleNamespace

from enabler.llm.anthropic import AnthropicClient
from enabler.llm.bedrock_converse import BedrockConverseClient, strip_fence
from enabler.llm.factory import create_llm

TOOLS = [{"name": "answer", "description": "Give your answer.",
          "parameters": {"type": "object", "properties": {"rating": {"type": "string", "enum": ["yes", "no"]}},
                         "required": ["rating"], "additionalProperties": False}}]
REPLY = '{"reasoning": "It fits.", "move": {"action": "answer", "args": {"rating": "yes"}}}'


class FakeMessages:
    def __init__(self):
        self.kwargs = None

    def create(self, **kwargs):
        self.kwargs = kwargs
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=REPLY)], model="m",
                               usage=SimpleNamespace(input_tokens=10, output_tokens=5), stop_reason="end_turn")


class FakeConverse:
    def __init__(self, text):
        self.text, self.kwargs = text, None

    def converse(self, **kwargs):
        self.kwargs = kwargs
        return {"output": {"message": {"role": "assistant", "content": [{"text": self.text}]}},
                "usage": {"inputTokens": 7, "outputTokens": 3}, "stopReason": "end_turn"}


def _claude(monkeypatch, cfg):
    fake = FakeMessages()
    monkeypatch.setattr(AnthropicClient, "_make_client", lambda self, cfg: SimpleNamespace(messages=fake))
    return AnthropicClient(cfg), fake


def test_claude_native_tools_by_default(monkeypatch):
    client, fake = _claude(monkeypatch, {"effort": "low"})
    client.complete("sys", [{"role": "user", "content": "q"}], TOOLS)
    assert fake.kwargs["tools"][0]["name"] == "answer"
    assert fake.kwargs["output_config"] == {"effort": "low"}
    assert fake.kwargs["system"] == "sys"


def test_claude_tools_in_prompt_structured(monkeypatch):
    client, fake = _claude(monkeypatch, {"effort": "low", "tools_in_prompt": True, "structured_output": True,
                            "max_reasoning_chars": 400, "thinking": {"type": "disabled"}})
    resp = client.complete("sys", [{"role": "user", "content": "q"}], TOOLS)
    assert "tools" not in fake.kwargs and "answer" in fake.kwargs["system"]
    fmt = fake.kwargs["output_config"]["format"]
    assert fake.kwargs["output_config"]["effort"] == "low" and fmt["type"] == "json_schema"
    assert fmt["schema"]["properties"]["reasoning"]["maxLength"] == 400
    assert fake.kwargs["thinking"] == {"type": "disabled"}
    assert resp.text == REPLY


def test_strip_fence():
    assert strip_fence("```json\n" + REPLY + "\n```") == REPLY
    assert strip_fence(REPLY) == REPLY


def test_converse_tools_in_prompt_and_agent_parses(monkeypatch):
    fake = FakeConverse("```json\n" + REPLY + "\n```")
    monkeypatch.setattr(BedrockConverseClient, "_make_client", lambda self, cfg: fake)
    client = create_llm({"provider": "bedrock_converse", "model": "google.gemma-3-27b-it", "aws_region": "eu-west-1",
                         "temperature": 0.7, "max_tokens": 512, "tools_in_prompt": True})
    resp = client.complete("sys", [{"role": "user", "content": "q"}], TOOLS)
    assert "toolConfig" not in fake.kwargs and "answer" in fake.kwargs["system"][0]["text"]
    assert fake.kwargs["inferenceConfig"] == {"maxTokens": 512, "temperature": 0.7}
    assert fake.kwargs["messages"] == [{"role": "user", "content": [{"text": "q"}]}]
    assert resp.text == REPLY and (resp.input_tokens, resp.output_tokens) == (7, 3)


def test_converse_native_tools(monkeypatch):
    fake = FakeConverse("ok")
    monkeypatch.setattr(BedrockConverseClient, "_make_client", lambda self, cfg: fake)
    client = BedrockConverseClient({"model": "x", "aws_region": "eu-west-1"})
    client.complete("sys", [{"role": "user", "content": "q"}], TOOLS)
    assert fake.kwargs["toolConfig"]["tools"][0]["toolSpec"]["name"] == "answer"
