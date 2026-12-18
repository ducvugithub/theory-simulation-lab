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
enabler/                     reusable building blocks (no theory-specific code)
  situations/                the world agents act in
    base.py                  SituationBase (rules as code), Observation, StepResult
    actions.py               ActionBase, ActionCall: what an agent can do (LLM agents get them as tools)
    builder.py               build_situation from config
  agents/                    who acts
    base.py                  AgentBase, Decision
    llm_agent.py             the generic LLMAgent
    builder.py               build_agent from config
  llm/                       model providers behind one interface
    base.py                  LLMClientBase, LLMResponse, provider registry
    anthropic.py             Claude API and Claude on Amazon Bedrock
    openai_compat.py         OpenAI, vLLM, Ollama, local Qwen
    mock.py                  free stand-in for dry runs and tests
    factory.py               create_llm from config
  storage/                   where results go
    jsonl.py                 append-only JSONL, resumable
    builder.py               build_storage from config
  runner.py                  plays every game of an experiment config
  cli.py                     the run / analyze commands every experiment's run.py uses
  report.py                  markdown tables and report sections experiments share
  registry.py                name -> class lookup; each experiment has its own
experiments/
  prisoners_dilemma/         simultaneous moves: cooperate or defect
  sheriff_of_nottingham_inspired/  4 players: pack, declare, bribe, negotiate, inspect
  tic_tac_toe/               two players, k in a row on an N x N board, judged against minimax
  personality_test/          personality questionnaires (IPIP-50, OEJTS, PVQ-21) for the same models
  wason_246/                 Wason's 2-4-6 task: find a secret rule by testing number sets (confirmation bias)
tests/
```

Every experiment folder has the same shape, mirroring the enabler:
`simulation_setup/` (game rules, actions, rule-based players), `analysis/`
(metrics, hypotheses, report), `configs/` (one file per experiment), `results/`,
plus `registry.py` and a `run.py` entry point.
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
