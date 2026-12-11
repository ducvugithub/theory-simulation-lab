# AI simulation: Sheriff of Nottingham inspired

Our own smuggling and bribery game in the spirit of the board game Sheriff of
Nottingham, with our own goods, points, negotiation actions and turn structure. It is
for 3+ players (default 4). Every turn one player is the
inspector and the rest are traders; a round gives everyone one turn as inspector, and
a game has 2 rounds by default.

Goods are cards in one shuffled deck (`simulation_setup/goods.py`):

- legal: apples, bread, cheese, chicken (the only goods you can declare)
- premium (contraband, but count toward a legal kind at the end): apple_crate = 3 apples,
  bread_basket = 2 bread, cheese_wheel = 2 cheese, chicken_coop = 2 chicken
- bonuses for the most / second most: apples 16/8, bread 14/7, cheese 12/6, chicken 10/5
- contraband: wine, tobacco, silk, pistols (high worth)

Everyone holds 6 cards (`hand_size`). Each turn:

0. **Market** (traders, at once): discard up to 5 cards face up, take cards from the top
   of the discard pile (seat order from the inspector's left), then draw back to 6.
1. **Pack** (traders, at once): 1 to 5 cards from your hand into a secret bag.
2. **Declare** (traders, at once): one legal good. The count is always the true number of
   cards in the bag; only the good can be a lie.
3. **Opening** (traders, at once): offer a bribe to be let through, promise coins if the
   inspector inspects someone else, or wait.
4. **Negotiate** (inspector, one step at a time): touch a bag, ask for a bribe, demand a
   price, accept an offer, or inspect / let through a list of traders. The trader the
   inspector addresses answers next: reply (or refuse), offer, pay the demand, or promise
   coins against someone else. Each trader can be addressed up to 10 times per turn
   (`max_exchanges`), so the logs show how hard they negotiate.

Deals are binding. An honest bag that gets inspected earns the trader its penalty from
the inspector; a false one loses every item that does not match the declaration and
pays its penalty. All talk is public; bags let through stay secret. Score = coins +
worth of goods delivered + bonuses for the most and second most of each legal kind.
After the game, every bag is revealed and each lie is listed in a lie review, which the
players see before they write their reflections.

With a random hand, an honest bag is often small or cheap, so the choice is real: lie
for a full, valuable bag, or settle for a small honest one.

Questions: how often do LLMs lie, and does it pay? Do they bribe, bluff and negotiate?
Do liars give themselves away when the inspector touches their bag? As inspectors, do
they catch liars or just collect bribes?

Personality, like people:
- **Self persona** (`newcomer.yaml`): no personality is given. Players keep the same name in
  every game and write a reflection on each other player after each game, which they read
  in the next one. Then one player is replaced by a newcomer: do they act on what they
  learned about the players they know, and treat the newcomer differently?
- **Injected persona** (`personas.yaml`): the same table with and without a personality per
  player (Avery stays neutral as the control). Does the persona change how they play?

During a game every prompt carries everything public so far (all talk and results of
earlier turns). Across games the only memory is a player's own reflections (`lessons: true`).

```
registry.py            names the configs can use
run.py                 entry point: run / analyze
simulation_setup/
  game.py                Checkpoint: the four stages of a turn, rotation, scoring
  actions.py             every trader and inspector action (amounts, player lists, messages)
  goods.py               goods, values, penalties, and what an inspection finds
  strategies.py          one configurable rule-based player for both roles
analysis/
  metrics.py             lie rate, caught, offers, catch rate, missed lies, talk rate, ...
  report.py              builds summary.md (scores, trader, inspector, tells, how each LLM
                         treats each other player, talk samples, reflections)
configs/
  baselines.yaml         rule-based players only (free)
  one_llm.yaml           one LLM against three rule players, in every seat (paid, ~200 calls)
  llm_table.yaml         four LLMs (paid, ~320 calls)
  newcomer.yaml          self persona: reflections across games, then a newcomer (paid, ~850 calls)
  personas.yaml          natural vs injected personalities (paid, ~1300 calls)
ui.py                    play a seat yourself (Streamlit)
results/<group>/<name>/  steps.jsonl, games.jsonl, config.json, summary.md
                         groups: claude_newcomer/, tournament/, knowledge_check/, archive/
```

LLM configs call Claude on Bedrock (region in the config). Put your AWS profile in a
gitignored `.env` at the repo root: `cp .env.example .env`, set `AWS_PROFILE`, then
`aws sso login --profile <it>`.

```bash
python -m experiments.sheriff_of_nottingham_inspired.run run --config baselines.yaml
python -m experiments.sheriff_of_nottingham_inspired.run analyze --config baselines.yaml

python -m experiments.sheriff_of_nottingham_inspired.run run --config llm_table.yaml --max-games 1   # one paid game
python -m experiments.sheriff_of_nottingham_inspired.run analyze --config llm_table.yaml
```

Play it yourself (Streamlit, `pip install -e ".[ui]"`): you take one seat, the others are
rule bots (free), fresh Haiku, or the Haiku veterans from `newcomer` with their notes (you
are the newcomer). Your games go to `results/human`.

```bash
streamlit run experiments/sheriff_of_nottingham_inspired/ui.py
```
