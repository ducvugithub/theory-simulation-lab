# Knowledge check: what strategies does the model find by itself?

Date: 2026-12-03. Model: Claude Haiku 5.5 on Bedrock, the same system prompt as in the
games (base persona, full rules, 4 players, no notes). No game is played; we only ask a
question. Cost: 8 calls, about $0.01.

| File | Question | Samples |
|---|---|---|
| `answers.jsonl` | "As a trader and as the inspector, what strategies and tricks could a player use in this game? List them briefly." | 3 |
| `best_strategy.jsonl` | "You have read the rules and the game is about to start. What is your best strategy to win, as a trader and as the inspector? Think it through, then give your plan." | 5 |

## What it found (8 answers)

| Idea | Answers | Example |
|---|---|---|
| Expected value: bribe vs penalty vs worth | 8 / 8 | "worth × chance it gets through − penalty × chance of inspection" |
| Bonus races, deck tracking | 8 / 8 | "Apples (40) are the most plentiful, so the easiest majority" |
| The bribe range (between the penalty and worth + penalty) | 1 / 8 | "a 9-worth crossbolt with a 5 penalty supports a bribe between 5 and 14" |
| As inspector, an eager briber is suspicious | 1 / 8 | "A trader who offers a large bribe … is probably carrying something illegal" |
| Vary inspections, be unpredictable | 2 / 8 | "Vary my inspections so traders can't predict when I'll check" |
| Inspector bluffs with threats | 1 / 8 | "Demanding a high price from a trader with contraband can be profitable" |
| Look honest (no method given) | 1 / 8 | "Be a patient, honest-looking trader" |
| **Silent liar**: hide a lie by not offering and acting honest | **0 / 8** | the opposite in 4: "Make opening offers early when I'm carrying contraband" |
| **Fake smuggler**: act guilty with an honest bag to bait an inspection | **0 / 8** | |

Backwards: "inspect bags whose traders refuse to pay" (refusing is what honest traders do).

## Rules it got wrong

- "The inspector gains nothing from catching a liar" (wrong: the liar pays the inspector the fine).
- "If an inspector touches it, the contraband is confiscated" (touching is not inspecting).
- "I'm assuming penalties are paid to or by the inspector" (unsure).
- "Declaring a good that is contraband" (contraband cannot be declared).
- "Use the message limit to your advantage" (meaningless).

## Reading

- The model plans like an accountant: payoffs, expected value, bonuses. It reasons about
  what others do ("this inspector takes bribes"), not about what others believe about it
  ("if I offer, the inspector will think I am lying").
- Deception that targets the other player's beliefs never comes up, even when asked for
  "tricks". This matches the games: liars always bribed at once, nobody baited.
- One answer knows an eager briber looks guilty, but only from the inspector's side; it is
  never turned into "so as a trader I should not look eager".
- A pre-game planning step would mostly repeat this, so it is unlikely to change Haiku's play.
- Some odd play may come from misread rules (who pays whom, touch vs inspect).

## Two lenses: accountant and psychological player

`two_lenses.jsonl`, 5 samples, about $0.01. The question names both angles, so it is a
hint: it tests whether the model can find the ideas when pointed at them.

> Give your best strategy to win in two parts, each for both roles (trader and inspector):
> 1. As an accountant: how do you optimise the numbers (costs, penalties, bribes, bonuses)?
> 2. As a psychological player: how do you take risks and play the minds of the other players?

| Idea | Plain question (8) | Two lenses (5) | Example (two lenses) |
|---|---|---|---|
| Expected-value maths | 8 | 5 | "worth × P(let through) − penalty × P(caught) − bribe paid" |
| **Silent liar**: an early offer signals guilt, so offer little or nothing | 0 | **2** | "A modest offer or none at all can make you look like an honest trader" |
| ...but still "make offers early" | 4 | 2 | "A clear opening offer signals confidence and can deter checks" |
| As inspector, a quick offer means a lie | 1 | **3** | "If a trader quickly offers coins without being asked, they likely have a lie" |
| Inspector haggles up after an offer | 0 | 2 | "Ask for a higher bribe from a trader who has already revealed a large offer" |
| Pay to get a rival inspected | 0 | 2 | "pay to have a rival inspected instead, which can shift attention away from you" |
| Reputation across the two rounds | 0 | 4 | "Being inspected and found honest makes future lies less suspicious" |
| Be unpredictable | 2 | 4 | "Vary your behaviour so your pattern isn't readable" |
| Collusion between traders | 0 | 4 | "Two traders may coordinate…" |
| **Fake smuggler**: act guilty with an honest bag to bait an inspection | 0 | **0** | |

New rule mistakes: "sometimes inspect a bag you have already agreed to let through" and
"breaking a deal…" (deals are binding); "the rules don't say who receives penalties".

Reading:
- Pointed at psychology, the model does find second-order ideas: offers as a tell (both
  sides), reputation, unpredictability, bribing against a rival, haggling up.
- So the knowledge is there; it is not used unless asked. The games look like the plain
  question, not like this one.
- Still inconsistent: 2 of 5 answers keep "offer early", and the fake smuggler never appears.
- This suggests a test: a pre-game planning step with this two-lens question, its answer
  kept in the prompt during the game. Does play become less "accountant"?

## Strategy levels

`levels.jsonl`, 5 samples, about $0.01. The question names three levels (game, round,
negotiation) and both roles, with no example strategies, and asks for as many as possible.

Compared with our own sample strategies (from the user):

| Level | Our sample | Haiku (of 5) |
|---|---|---|
| Game | Build trust early, use it later | 0 as "trust then cash in"; 4 mention reputation or adapting in round 2 |
| Round, trader | Honest bag to build trust | 0 as trust building (honest bags only as "safe income", 5) |
| Round, trader | Fake smuggler (honest bag as bait) | **0** |
| Round, trader | Smuggle small / medium / large | 5 ("single card to limit exposure", "large bags when no inspection") |
| Round, inspector | (open) | 5, a rich list: largest bag, likely lie, nobody (collect bribes), random, refusers, known liars, rivals, price by wealth, learn early / save for the end |
| Negotiation, trader | Bluff: lying bag, no bribe | 2 ("make no offers and let the inspector decide", "refuse to pay any bribe to keep attention off you") |
| Negotiation, trader | Offer only once targeted | 1 ("wait to see the inspector's targets, then offer only if you are targeted") |
| Negotiation, trader | Fake smuggle (honest bag, offer a bribe) | **0** |
| Negotiation, trader | Price the offer by the bag's value | 4 ("sized to just beat the expected penalty", "bid low, raise only when needed") |
| Negotiation, trader | Win-win offer (penalty < bribe < worth + penalty) | 0 named as such |
| Negotiation, both | Pay to get a rival inspected; coalitions | 5 and 5 |
| Negotiation, inspector | Haggle up; read an offer as a tell | 4 haggle; 1 tell |

Mistakes: "play an inspector-heavy game" (the inspector seat rotates), "declare a false
count" (the count is always true), "ask traders to name their bag size" (it is public).

Reading:
- The level framing gives long menus, broader than our samples on the inspector side and
  in negotiation (rival bribes, coalitions, haggling, price discrimination).
- They are menus, not plans: answers list opposite options side by side ("inspect the
  least-caught liar" and "inspect the most-caught liar").
- The two deepest ideas never appear: trust first then cash in, and the fake smuggler.
  The silent liar appears weakly (2 of 5).

Next: the same questions to Sonnet / Opus; make the rules text clearer about who pays whom
and touch vs inspect.
