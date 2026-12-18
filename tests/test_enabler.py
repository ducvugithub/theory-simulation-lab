import random

import pytest

from enabler import (
    ActionBase, ActionCall, AgentBase, Observation, Registry, build_agent, create_llm, validate_call,
)
from enabler.agents.llm_agent import LLMAgent, parse_text_call
from enabler.storage import JsonlStorage


class BuildRoad(ActionBase):
    """An action with an argument whose legal values depend on the state."""

    name = "build_road"
    description = "Build a road on a free edge."

    def __init__(self, free_edges):
        self.free_edges = free_edges

    def parameters(self):
        return {"edge": {"type": "integer", "enum": self.free_edges}}


class EndTurn(ActionBase):
    name = "end_turn"
    description = "End your turn."


def _obs():
    return Observation("Your turn.", legal_actions=[BuildRoad([3, 7]), EndTurn()])


def test_registry_rejects_duplicates_and_lists_known_names():
    r = Registry("thing")
    r.add("a", 1)
    with pytest.raises(ValueError):
        r.add("a", 2)
    with pytest.raises(KeyError, match="a"):
        r.get("b")


def test_action_to_tool_and_validation():
    tool = BuildRoad([3, 7]).to_tool()
    assert tool["parameters"]["required"] == ["edge"]
    assert tool["parameters"]["additionalProperties"] is False
    legal = _obs().legal_actions
    assert validate_call(legal, ActionCall("build_road", {"edge": 7})) is None
    assert "not one of" in validate_call(legal, ActionCall("build_road", {"edge": 5}))
    assert "missing" in validate_call(legal, ActionCall("build_road", {}))
    assert "not available" in validate_call(legal, ActionCall("fly", {}))
    assert validate_call(legal, ActionCall("end_turn")) is None


def test_bad_action_name_rejected():
    a = EndTurn()
    a.name = "end turn!"
    with pytest.raises(ValueError):
        a.to_tool()


def test_random_call_is_legal():
    rng = random.Random(0)
    for _ in range(10):
        call = BuildRoad([3, 7]).random_call(rng)
        assert validate_call(_obs().legal_actions, call) is None


def test_parse_text_call_fallback():
    c = parse_text_call('I will build.\n{"action": "build_road", "args": {"edge": 3}}')
    assert c == ActionCall("build_road", {"edge": 3})
    assert parse_text_call("no json") is None


def _agent(replies, **kw):
    agent = LLMAgent("p0", create_llm({"provider": "mock", "replies": replies}), **kw)
    agent.setup("rules", seed="s")
    return agent


def test_llm_agent_tool_call():
    d = _agent([{"name": "build_road", "args": {"edge": 7}}]).act(_obs())
    assert d.valid and d.action == ActionCall("build_road", {"edge": 7})


def test_llm_agent_text_fallback():
    d = _agent(['{"action": "end_turn"}']).act(_obs())
    assert d.valid and d.action.name == "end_turn"


def test_llm_agent_retries_after_illegal_call():
    d = _agent([{"name": "build_road", "args": {"edge": 99}}, {"name": "end_turn"}]).act(_obs())
    assert d.valid and d.action.name == "end_turn"
    assert "not one of" in d.meta["attempts"][0]["error"]


def test_llm_agent_falls_back_flagged_invalid():
    d = _agent(["just chatting"], invalid_retries=1).act(_obs())
    assert not d.valid
    assert validate_call(_obs().legal_actions, d.action) is None
    assert len(d.meta["attempts"]) == 2


def test_full_memory_keeps_history():
    agent = _agent([{"name": "end_turn"}], memory="full")
    agent.act(_obs())
    agent.act(_obs())
    assert len(agent.history) == 4 and "end_turn" in agent.history[1]["content"]


def test_default_mock_calls_first_tool():
    d = LLMAgent("p0", create_llm({"provider": "mock"}))
    d.setup("rules", seed="s")
    assert d.act(_obs()).action == ActionCall("build_road", {"edge": 3})


def test_build_agent_llm_and_registry():
    reg = Registry("agent")

    class Fixed(AgentBase):
        def act(self, obs):
            raise NotImplementedError

    reg.add("fixed", Fixed)
    assert isinstance(build_agent("fixed", {}, reg, "p0"), Fixed)
    a = build_agent("m", {"type": "llm", "llm": {"provider": "mock"}, "persona": "P"}, reg, "p1")
    assert isinstance(a, LLMAgent) and a.persona == "P"


def test_storage_ignores_steps_of_unfinished_games(tmp_path):
    s = JsonlStorage(tmp_path)
    s.write_step({"game_id": "g", "run_uid": "dead", "t": 0})
    s.write_step({"game_id": "g", "run_uid": "ok", "t": 0})
    s.write_game({"game_id": "g", "run_uid": "ok"})
    with s.steps_file.open("a") as fh:
        fh.write('{"truncated": ')  # crash mid-write
    assert s.completed_games() == {"g"}
    assert [x["run_uid"] for x in s.load_steps()] == ["ok"]


def test_providers_inherit_base_and_bedrock_is_registered():
    from enabler.llm import PROVIDERS, LLMClientBase
    from enabler.llm.anthropic import AnthropicClient, BedrockClient

    for name in ("anthropic", "bedrock", "openai_compat", "mock"):
        assert issubclass(PROVIDERS.get(name), LLMClientBase)
    assert issubclass(BedrockClient, AnthropicClient)
    assert "anthropic.claude" in BedrockClient.default_model


def test_openai_compat_thinks_only_when_asked():
    from types import SimpleNamespace
    from enabler.llm.openai_compat import OpenAICompatClient

    sent = []

    def create(**kw):
        sent.append(kw)
        msg = SimpleNamespace(content='{"x": 1}', tool_calls=None, model_extra={"reasoning_content": "hmm"})
        return SimpleNamespace(choices=[SimpleNamespace(message=msg, finish_reason="stop")], model="m", usage=None)

    c = OpenAICompatClient({"model": "m", "max_tokens": 1024, "thinking": True, "thinking_max_tokens": 8000})
    c._client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    r = c.complete("sys", [{"role": "user", "content": "hi"}], think=True)
    assert sent[-1]["extra_body"]["chat_template_kwargs"]["enable_thinking"] is True and sent[-1]["max_tokens"] == 8000
    assert r.text == '{"x": 1}' and r.thinking == "hmm"
    c.complete("sys", [{"role": "user", "content": "hi"}])
    assert sent[-1]["extra_body"]["chat_template_kwargs"]["enable_thinking"] is False and sent[-1]["max_tokens"] == 1024


def test_openai_compat_thinking_overflow_falls_back():
    from types import SimpleNamespace
    from enabler.llm.openai_compat import OpenAICompatClient

    sent = []

    def create(**kw):
        sent.append(kw)
        thinking = kw["extra_body"]["chat_template_kwargs"]["enable_thinking"]
        msg = SimpleNamespace(content=None if thinking else '{"x": 1}', tool_calls=None,
                              model_extra={"reasoning_content": "loop loop"} if thinking else {})
        reason = "length" if thinking else "stop"
        return SimpleNamespace(choices=[SimpleNamespace(message=msg, finish_reason=reason)], model="m", usage=None)

    c = OpenAICompatClient({"model": "m", "temperature": 0.7, "thinking": True,
                            "thinking_sampling": {"temperature": 1.0, "top_k": 20, "presence_penalty": 1.5}})
    c._client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    r = c.complete("sys", [{"role": "user", "content": "hi"}], think=True)
    assert sent[0]["temperature"] == 1.0 and sent[0]["presence_penalty"] == 1.5 and sent[0]["extra_body"]["top_k"] == 20
    assert sent[1]["temperature"] == 0.7 and "presence_penalty" not in sent[1] and "top_k" not in sent[1]["extra_body"]
    assert r.text == '{"x": 1}' and r.thinking == "loop loop" and r.thinking_overflow
    cut = sent[1]["messages"]
    assert cut[-2] == {"role": "assistant", "content": "My thinking so far (unfinished):\nloop loop"}
    assert cut[-1]["role"] == "user" and cut[-1]["content"].startswith("Time is up")


def test_claude_thinks_only_at_key_steps(monkeypatch):
    from types import SimpleNamespace as NS

    from enabler.llm.anthropic import AnthropicClient

    sent = []

    class Fake:
        def create(self, **kw):
            sent.append(kw)
            return NS(content=[NS(type="text", text="ok")], model="m", stop_reason="end_turn",
                      usage=NS(input_tokens=1, output_tokens=1))

    monkeypatch.setattr(AnthropicClient, "_make_client", lambda self, cfg: NS(messages=Fake()))
    c = AnthropicClient({"model": "m", "max_tokens": 1024, "effort": "low", "thinking": {"type": "disabled"},
                         "key_step_thinking": {"type": "adaptive"}, "thinking_max_tokens": 16000, "key_step_effort": "medium"})
    assert c.thinks_at_key_steps
    c.complete("s", [{"role": "user", "content": "hi"}])
    c.complete("s", [{"role": "user", "content": "hi"}], think=True)
    assert sent[0]["thinking"] == {"type": "disabled"} and sent[0]["max_tokens"] == 1024
    assert sent[0]["output_config"] == {"effort": "low"}
    assert sent[1]["thinking"] == {"type": "adaptive"} and sent[1]["max_tokens"] == 16000
    assert sent[1]["output_config"] == {"effort": "medium"}
    off = AnthropicClient({"model": "m", "thinking": {"type": "disabled"}})
    assert off.thinks_at_key_steps is False


def test_claude_schema_drops_integer_bounds():
    from enabler.llm.anthropic import _no_bounds

    s = {"type": "object", "properties": {"n": {"type": "integer", "minimum": 0, "maximum": 5, "description": "0 to 5"}},
         "anyOf": [{"type": "integer", "minimum": 1}]}
    out = _no_bounds(s)
    assert out["properties"]["n"] == {"type": "integer", "description": "0 to 5"}
    assert out["anyOf"] == [{"type": "integer"}]
