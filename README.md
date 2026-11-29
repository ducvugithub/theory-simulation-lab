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
