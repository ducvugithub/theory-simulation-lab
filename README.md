# theory-simulation-lab

Simulate theories with LLM agents and check whether the agents behave as the theory predicts.

Each experiment follows one loop:

1. **Theory**: pick a theory and state what it predicts (e.g. Nash equilibrium, tit-for-tat, fairness norms).
2. **Simulation**: let LLM agents play the scenario many times, across models and seeds.
3. **Test**: compare observed behaviour with the prediction and measure the deviation.

## Starting scope

- Game theory: prisoner's dilemma, ultimatum game, public goods game.
- Social theories: cooperation, norms, segregation.
- Board and strategy games, played through existing engines (OpenSpiel, PettingZoo).

More theory areas will follow.

## Structure

```
enabler/                  reusable building blocks (no theory-specific code)
  actions.py              ActionBase, ActionCall: what an agent can do; LLM agents get them as tools
  llm_factory.py          LLMClientBase + providers: Claude API, Bedrock, OpenAI-compatible (vLLM, Ollama, Qwen), mock
  agent_builder.py        AgentBase, generic LLMAgent, build_agent from config
  situation_builder.py    SituationBase (rules as code), build_situation from config
  storage_builder.py      append-only JSONL, resumable
  runner.py               runs matchups x seeds x repeats, skips finished games
  registry.py             name -> class lookup; each experiment has its own
experiments/
  prisoners_dilemma/      first experiment: see its README
tests/
```

An experiment folder holds its own rules (`situation.py`), actions (`actions.py`),
rule-based agents (`strategies.py`), registry, hypotheses, configs, analysis and results.
LLM agents need no code: the generic `LLMAgent` is configured in YAML.

Each turn, the situation says who acts and gives each of them an observation: the state
as text plus the legal actions. An LLM agent gets those actions as tools and calls one.
An illegal call is retried once, then replaced by a random legal action and flagged invalid. Experiments import from `enabler`,
never the other way round.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -e ".[dev,anthropic,openai]"
.venv/bin/pytest
```

Claude needs `ANTHROPIC_API_KEY` (or an `ant auth login` profile). Bedrock uses your AWS
credentials (`aws_profile` in the config, or the default chain). OpenAI-compatible
servers read `OPENAI_API_KEY` or the variable named by `api_key_env`.
