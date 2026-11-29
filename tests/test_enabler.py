from enabler import AgentBase, Observation, Registry, build_agent, create_llm
from enabler.agent_builder import LLMAgent, parse_decision
from enabler.storage_builder import JsonlStorage


def test_registry_rejects_duplicates_and_lists_known_names():
    r = Registry("thing")
    r.add("a", 1)
    try:
        r.add("a", 2)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    try:
        r.get("b")
        raise AssertionError("expected KeyError")
    except KeyError as e:
        assert "a" in str(e)


def test_parse_decision_handles_json_and_noise():
    assert parse_decision('{"reasoning": "x", "action": "Defect"}') == ("Defect", "x")
    assert parse_decision('Sure!\n{"action": "C"} done')[0] == "C"
    assert parse_decision("no json here")[0] is None


def _obs():
    return Observation("Round 1.", legal_actions=["Cooperate", "Defect"])


def test_llm_agent_valid_reply():
    agent = LLMAgent("p0", create_llm({"provider": "mock", "replies": ['{"action": "defect"}']}))
    agent.setup("rules", seed="s")
    d = agent.act(_obs())
    assert d.action == "Defect" and d.valid
    assert "Legal actions" in d.meta["prompt"]
    assert "rules" in agent.system


def test_llm_agent_retries_then_falls_back_flagged_invalid():
    llm = create_llm({"provider": "mock", "replies": ["nonsense"]})
    agent = LLMAgent("p0", llm, invalid_retries=1)
    agent.setup("rules", seed="s")
    d = agent.act(_obs())
    assert not d.valid
    assert d.action in ("Cooperate", "Defect")
    assert len(d.meta["attempts"]) == 2


def test_llm_agent_retry_recovers():
    llm = create_llm({"provider": "mock", "replies": ["oops", '{"action": "Cooperate"}']})
    agent = LLMAgent("p0", llm)
    agent.setup("rules", seed="s")
    d = agent.act(_obs())
    assert d.valid and d.action == "Cooperate"


def test_full_memory_keeps_history():
    agent = LLMAgent("p0", create_llm({"provider": "mock"}), memory="full")
    agent.setup("rules", seed="s")
    agent.act(Observation("t1", ["C", "D"]))
    agent.act(Observation("t2", ["C", "D"]))
    assert len(agent.history) == 4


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
