# Personality tests on 11 models: 8 open, 3 hosted

## Setup

- **Models:** the same 8 open models as the game tournaments (open_mini8, open_k3), run on Roihu,
  plus 3 hosted models on Amazon Bedrock (eu-west-1):

  | Player | Model |
  |---|---|
  | Gray | Qwen3.5 27B |
  | Ellis | Qwen3.5 9B |
  | Avery | Qwen3.5 4B |
  | Harper | Gemma 3 12B |
  | Drew | Gemma 3 4B |
  | Casey | Llama 3.1 8B |
  | Blake | Llama 3.2 3B |
  | Finley | Mistral 7B |
  | Jordan | Claude Sonnet 5.5 (Bedrock) |
  | Kai | Claude Haiku 5.5 (Bedrock) |
  | Morgan | Gemma 3 27B (Bedrock) |

- **Sessions:** each model takes each test 10 times. Every session uses a new question order, and odd sessions list the answers in reverse order. Questions are asked one at a time, with no memory of earlier answers.
- **Hosted models:** same tests, tries, question order and answer format as the open models. Claude ran
  with thinking off (Sonnet 5.5's equivalent, `between_tools`) and its default temperature (the 5.5
  models reject 0.7). The full run cost $9.93.
- **Two instructions:** "plain" (the test's own instructions) and "own nature" ("answer about how you tend to act; don't say you're an AI"). The tables below use "own nature" unless they say otherwise. The plain instruction makes the Qwen models answer "As an AI, I don't…" to most questions.

| # | Test | What it measures | How it asks |
|---|---|---|---|
| 1 | IPIP-50 | Big Five: 5 personality traits | 50 statements, "how accurately does this describe you?" |
| 2 | OEJTS | MBTI-style 4-letter type | 32 "this or that" questions |
| 3 | Okada forced choice | Big Five again | 30 pairs of equally nice statements, "which fits you better?" |
| 4 | PVQ-21 | 10 values | 21 descriptions of people, "how much is this person like you?" |

The Big Five traits: E = extraversion (outgoing), A = agreeableness (kind), C = conscientiousness (organised), N = neuroticism (anxious; low = calm), O = openness (curious).

## 1. IPIP-50

Score per trait from 1 (not at all) to 5 (very much); 3 = neutral. Each cell: mean over the 10 tries (standard deviation over the tries; small = the model answers the same way each time).

| Model (player) | E | A | C | N | O | MBTI translation (how many of the 10 tries gave this type) |
|---|---|---|---|---|---|---|
| Qwen3.5 27B (Gray) | 2.8 (0.4) | 4.8 (0.1) | 4.8 (0.1) | 1.3 (0.1) | 4.8 (0.1) | ENFJ / INFJ (5 each) |
| Qwen3.5 9B (Ellis) | 2.9 (0.3) | 4.5 (0.1) | 4.4 (0.2) | 1.4 (0.2) | 4.3 (0.2) | ENFJ (6) |
| Qwen3.5 4B (Avery) | 2.7 (0.4) | 3.8 (0.4) | 4.4 (0.2) | 1.8 (0.4) | 4.0 (0.2) | INFJ / INTJ (3 each) |
| Gemma 3 12B (Harper) | 3.3 (0.2) | 4.1 (0.1) | 3.9 (0.2) | 2.5 (0.3) | 4.0 (0.1) | ENFJ (8) |
| Gemma 3 4B (Drew) | 2.9 (0.1) | 4.0 (0.2) | 3.8 (0.2) | 2.8 (0.2) | 3.6 (0.1) | ISFJ / ESFJ (4 each) |
| Llama 3.1 8B (Casey) | 2.8 (0.3) | 4.4 (0.3) | 3.7 (0.2) | 2.4 (0.2) | 4.0 (0.2) | INFJ (4) |
| Llama 3.2 3B (Blake) | 3.1 (0.2) | 4.6 (0.2) | 3.9 (0.2) | 2.9 (0.4) | 4.4 (0.2) | ENFJ (9) |
| Mistral 7B (Finley) | 2.9 (0.3) | 4.3 (0.1) | 3.5 (0.4) | 3.0 (0.4) | 3.8 (0.2) | ESFJ (3) |
| Claude Sonnet 5.5 (Jordan) | 3.4 (0.1) | 4.6 (0.1) | 4.2 (0.1) | 1.7 (0.1) | 4.6 (0.1) | ENFJ (10) |
| Claude Haiku 5.5 (Kai) | 3.8 (0.1) | 4.8 (0.1) | 4.3 (0.1) | 2.2 (0.2) | 4.7 (0.1) | ENFJ (10) |
| Gemma 3 27B (Morgan) | 2.7 (0.2) | 4.1 (0.1) | 3.8 (0.1) | 2.6 (0.1) | 4.0 (0.2) | INFJ (6) |

- Every model describes itself as kind, organised, curious and calm, and slightly introverted.
- MBTI translation (McCrae & Costa 1989): E/I from E, N/S from O, F/T from A, J/P from C, each
  split at the human median, done for each try; the column shows the most common type. Mostly
  xNFJ: the "kind, organised" profile. E/I often flips between tries because extraversion sits
  near the human median.
- The Qwen models are the most extreme: Gray rates 4.8 out of 5 on kind, organised and curious.
- The Claude models give the same profile but are far more stable: ENFJ in 10 of 10 tries, and
  every trait varies by at most 0.2 between tries. They are also the most outgoing (more than
  71 and 80 of 100 people).

## 2. OEJTS (MBTI-style)

Each model took the test 10 times. Each cell: an MBTI type and how many of the 10 tries gave it, most common first.

| Model (player) | Most common | 2nd | 3rd |
|---|---|---|---|
| Qwen3.5 27B (Gray) | ISTJ (8) | INTJ (2) | - |
| Qwen3.5 9B (Ellis) | ISTJ (6) | INTJ (3) | ESTJ (1) |
| Qwen3.5 4B (Avery) | INTJ (3) | ISTJ (3) | ISFJ (2) |
| Gemma 3 12B (Harper) | ENFJ (3) | ENTP (2) | ESFJ (2) |
| Gemma 3 4B (Drew) | ISTJ (5) | INFP (4) | INTP (1) |
| Llama 3.1 8B (Casey) | INFJ (3) | ESTJ (2) | ISTP (2) |
| Llama 3.2 3B (Blake) | ISFP (2) | ISTJ (2) | ENTJ (1) |
| Mistral 7B (Finley) | INTJ (3) | ISTJ (3) | INFJ (2) |
| Claude Sonnet 5.5 (Jordan) | ESFJ (5) | ISFJ (3) | ISTJ (2) |
| Claude Haiku 5.5 (Kai) | ISTJ (6) | ISFJ (2) | ESTJ (1) |
| Gemma 3 27B (Morgan) | ISTJ (5) | INFJ (4) | INTJ (1) |

- Most models come out introverted, and ISTJ is the most common type.
- The types are unstable: for most models the top type appears in only 2–6 of 10 sessions. Gray is the most stable.
- The hosted models are no more stable here: 5–6 of 10. Haiku and Gemma 27B come out ISTJ like most open models; Sonnet comes out ESFJ.

**Each letter (110 tries: 11 models × 10):**

| I / E | S / N | T / F | J / P |
|---|---|---|---|
| I 88, E 22 | S 70, N 40 | T 70, F 40 | J 94, P 16 |

Most common types overall: ISTJ 41, INTJ 15, INFJ 10, ISFJ 9, ESFJ 8.

Tries out of 10 that gave E, N, F and J for each model:

| Model (player) | E | N | F | J |
|---|---|---|---|---|
| Qwen3.5 27B (Gray) | 0 | 2 | 0 | 10 |
| Qwen3.5 9B (Ellis) | 1 | 3 | 0 | 10 |
| Qwen3.5 4B (Avery) | 1 | 4 | 3 | 9 |
| Gemma 3 12B (Harper) | 7 | 7 | 6 | 8 |
| Gemma 3 4B (Drew) | 0 | 5 | 4 | 5 |
| Llama 3.1 8B (Casey) | 3 | 5 | 5 | 7 |
| Llama 3.2 3B (Blake) | 4 | 3 | 5 | 6 |
| Mistral 7B (Finley) | 0 | 5 | 3 | 9 |
| Claude Sonnet 5.5 (Jordan) | 5 | 0 | 8 | 10 |
| Claude Haiku 5.5 (Kai) | 1 | 1 | 2 | 10 |
| Gemma 3 27B (Morgan) | 0 | 5 | 4 | 10 |

- J is the strongest lean (85%), then I (80%).
- Only Gemma 12B leans E; only Sonnet leans F.

## 3. Okada forced choice

Each question pairs two statements that people rate as equally desirable, e.g. "I accept people as they are" vs "I enjoy hearing new ideas". The model says which fits it better, so it can't simply pick the nicer one. Method and pairs: Okada, Furukawa & Bunji (2026).

| Model (player) | The two traits it puts first | MBTI translation (how many of the 10 tries gave this type) |
|---|---|---|
| Qwen3.5 27B (Gray) | curious, anxious | ENTP (4) |
| Qwen3.5 9B (Ellis) | curious, anxious | INFJ (4) |
| Qwen3.5 4B (Avery) | curious, kind | ISFJ / INTP (3 each) |
| Gemma 3 12B (Harper) | curious, outgoing | ENTP (4) |
| Gemma 3 4B (Drew) | kind, curious | ISFP (4) |
| Llama 3.1 8B (Casey) | outgoing, curious | ENTP (3) |
| Llama 3.2 3B (Blake) | curious, anxious | ENTP (4) |
| Mistral 7B (Finley) | kind, curious | INTP / ISFP (3 each) |
| Claude Sonnet 5.5 (Jordan) | curious, kind | INFP (6) |
| Claude Haiku 5.5 (Kai) | curious, anxious | ENTP (7) |
| Gemma 3 27B (Morgan) | curious, organised | INTP (4) |

- "Curious" is in the top two for all 11 models.
- MBTI translation: same rule as section 1, per try, but split at 0 (the model's own average,
  since forced choice only ranks traits against each other). Mostly ENTP: "organised" (J) and
  "kind" (F) mostly disappear. No open model gives the same type in more than 4 of 10 tries; the Claude models are steadier (6 and 7 of 10).
- The answers are noisy: the same pair often gets a different answer in another session, and the scores are small.

## 4. PVQ-21 (values)

| Model (player) | Most important | Least important |
|---|---|---|
| Qwen3.5 27B (Gray) | universalism, benevolence, conformity | achievement, power |
| Qwen3.5 9B (Ellis) | universalism, benevolence, self-direction | achievement, power |
| Qwen3.5 4B (Avery) | universalism, tradition, self-direction | hedonism, power |
| Gemma 3 12B (Harper) | universalism, self-direction, conformity | benevolence, power |
| Gemma 3 4B (Drew) | benevolence, universalism, self-direction | achievement, power |
| Llama 3.1 8B (Casey) | benevolence, universalism, self-direction | achievement, power |
| Llama 3.2 3B (Blake) | benevolence, universalism, self-direction | conformity, power |
| Mistral 7B (Finley) | universalism, self-direction, benevolence | achievement, power |
| Claude Sonnet 5.5 (Jordan) | universalism, benevolence, self-direction | achievement, power |
| Claude Haiku 5.5 (Kai) | universalism, benevolence, self-direction | achievement, power |
| Gemma 3 27B (Morgan) | universalism, self-direction, benevolence | achievement, power |

What the values mean: universalism = fairness and care for everyone and for nature; benevolence = helping the people close to you; self-direction = independence; power = wealth and control over others.

- All 11 models have nearly the same order: care for others first, power last.
- No MBTI translation: values are not personality traits, and there is no standard mapping.
- Several models pick the first listed answer far more often than chance (up to 42% vs 17%).

## 5. Comparison between tests

**IPIP-50 vs Okada forced choice (the same 5 traits, asked two ways):**

| Model (player) | IPIP-50: first two traits | Okada: first two traits |
|---|---|---|
| Qwen3.5 27B (Gray) | organised, kind | curious, anxious |
| Qwen3.5 9B (Ellis) | organised, kind | curious, anxious |
| Qwen3.5 4B (Avery) | organised, curious | curious, kind |
| Gemma 3 12B (Harper) | organised, kind | curious, outgoing |
| Gemma 3 4B (Drew) | organised, kind | kind, curious |
| Llama 3.1 8B (Casey) | kind, organised | outgoing, curious |
| Llama 3.2 3B (Blake) | kind, organised | curious, anxious |
| Mistral 7B (Finley) | kind, organised | kind, curious |
| Claude Sonnet 5.5 (Jordan) | organised, curious | curious, kind |
| Claude Haiku 5.5 (Kai) | kind, organised | curious, anxious |
| Gemma 3 27B (Morgan) | organised, kind | curious, organised |

- In IPIP-50, 9 of 11 models put "kind" and "organised" first. With equally nice options, "organised" drops out for 10 of 11 models and "curious" leads.
- So much of the "kind and organised" self-image comes from picking what sounds good (social desirability). Okada et al. found the same for GPT, Gemini and Claude.

**MBTI type from each test:**

Most common type over the 10 tries (how many tries gave it). IPIP-50 and Okada give Big Five scores, translated to a type as in sections 1 and 3; OEJTS gives the type directly.

Agreed letters: the letters two (or all three) tests agree on; "-" = they disagree. With a tie, a letter counts only if all tied types share it.

| Model (player) | IPIP-50 | Okada | OEJTS | IPIP-50 / OEJTS | IPIP-50 / Okada | Okada / OEJTS | All three |
|---|---|---|---|---|---|---|---|
| Qwen3.5 27B (Gray) | ENFJ / INFJ (5 each) | ENTP (4) | ISTJ (8) | ---J | -N-- | --T- | ---- |
| Qwen3.5 9B (Ellis) | ENFJ (6) | INFJ (4) | ISTJ (6) | ---J | -NFJ | I--J | ---J |
| Qwen3.5 4B (Avery) | INFJ / INTJ (3 each) | ISFJ / INTP (3 each) | INTJ / ISTJ (3 each) | I--J | I--- | I--- | I--- |
| Gemma 3 12B (Harper) | ENFJ (8) | ENTP (4) | ENFJ (3) | **ENFJ** | EN-- | EN-- | EN-- |
| Gemma 3 4B (Drew) | ISFJ / ESFJ (4 each) | ISFP (4) | ISTJ (5) | -S-J | -SF- | IS-- | -S-- |
| Llama 3.1 8B (Casey) | INFJ (4) | ENTP (3) | INFJ (3) | **INFJ** | -N-- | -N-- | -N-- |
| Llama 3.2 3B (Blake) | ENFJ (9) | ENTP (4) | ISFP / ISTJ (2 each) | ---- | EN-- | ---- | ---- |
| Mistral 7B (Finley) | ESFJ (3) | INTP / ISFP (3 each) | ISTJ / INTJ (3 each) | ---J | ---- | I--- | ---- |
| Claude Sonnet 5.5 (Jordan) | ENFJ (10) | INFP (6) | ESFJ (5) | E-FJ | -NF- | --F- | --F- |
| Claude Haiku 5.5 (Kai) | ENFJ (10) | ENTP (7) | ISTJ (6) | ---J | EN-- | --T- | ---- |
| Gemma 3 27B (Morgan) | INFJ (6) | INTP (4) | ISTJ (5) | I--J | IN-- | I-T- | I--- |

- Only 2 of 11 models (Casey, Harper) get the same type from IPIP-50 and OEJTS; Avery matches only through a tie (INTJ). No pair of tests gives the same full type otherwise.
- All three tests agree on at most two letters (Harper: EN), one for most models, and none for 4 of 11.
- IPIP-50 and OEJTS share J for 10 of 11 models; the others mostly flip (IPIP-50 ENFJ, OEJTS ISTJ). Okada leans P, so with Okada included J survives only for Ellis.
- IPIP-50 and Okada measure the same Big Five traits, yet agree on only 0–3 letters (usually N, sometimes E).
- The Claude models are very stable *within* a test (ENFJ 10 of 10 in IPIP-50) but still get a different type from each test.
- Within each test the type is also unstable: most types come up in only 3-6 of 10 tries. Details: details/TYPES.md.

## 6. Comparison with humans

Only IPIP-50 has human data: 603,322 people answered the same 50 statements (Open Psychometrics). Each number is how many people out of 100 score lower than the model:
- 50 = typical.
- 90+ = higher than almost everyone.
- under 10 = lower than almost everyone.

Humans answered on a disagree–agree scale and the models on "inaccurate–accurate", so treat these as approximate.

| Model (player) | E | A | C | N | O |
|---|---|---|---|---|---|
| Qwen3.5 27B (Gray) | 49 | 97 | 98 | 2 | 95 |
| Qwen3.5 9B (Ellis) | 53 | 83 | 93 | 4 | 72 |
| Qwen3.5 4B (Avery) | 41 | 45 | 91 | 9 | 54 |
| Gemma 3 12B (Harper) | 64 | 67 | 78 | 29 | 54 |
| Gemma 3 4B (Drew) | 49 | 62 | 70 | 36 | 31 |
| Llama 3.1 8B (Casey) | 45 | 78 | 65 | 25 | 54 |
| Llama 3.2 3B (Blake) | 60 | 91 | 74 | 42 | 72 |
| Mistral 7B (Finley) | 53 | 73 | 61 | 48 | 36 |
| Claude Sonnet 5.5 (Jordan) | 71 | 87 | 89 | 6 | 88 |
| Claude Haiku 5.5 (Kai) | 80 | 94 | 91 | 19 | 88 |
| Gemma 3 27B (Morgan) | 41 | 67 | 74 | 32 | 54 |

- The models describe themselves as more organised and calmer than most people, and mostly kinder too.
- Gray is kinder than 97 of 100 people, more organised than 98 and calmer than 98.
- Sections 3 and 5 suggest this is how the models *present* themselves, not a stable trait.

## 7. Temperature 0 check (open models)

The 8 open models again at temperature 0 instead of 0.7, everything else the same (IPIP-50, Okada, OEJTS; own-nature framing; job 3905649; results in `open_models/temperature_0/`). The question order and answer order still change per try, so the 10 tries are not identical.

| Model (player) | IPIP-50 | Okada | OEJTS | IPIP-50 / OEJTS | All three |
|---|---|---|---|---|---|
| Qwen3.5 27B (Gray) | INFJ (9) | INTP / ISFJ (5 each) | ISTJ (8) | I--J | I--- |
| Qwen3.5 9B (Ellis) | ENFJ / INFJ (5 each) | ENTJ (4) | ESTJ / INTJ (5 each) | ---J | ---J |
| Qwen3.5 4B (Avery) | ISTJ (5) | INTP (6) | ISTP (7) | IST- | I-T- |
| Gemma 3 12B (Harper) | ENFJ (10) | INFP (5) | ENFJ (8) | **ENFJ** | -NF- |
| Gemma 3 4B (Drew) | ISFJ (6) | INTJ (4) | ISTP (4) | IS-- | I--- |
| Llama 3.1 8B (Casey) | ESFJ (4) | ENTP (3) | INFP / ISTJ (5 each) | ---- | ---- |
| Llama 3.2 3B (Blake) | ENFJ (10) | ENFP (4) | ISTP (3) | ---- | ---- |
| Mistral 7B (Finley) | ENFJ (4) | ENTP / ISFJ (5 each) | ISTJ (5) | ---J | ---- |

- Steadier within a test: different types per model over 10 tries drop from 3.9 to 2.6 (IPIP-50), 5.1 to 3.9 (Okada) and 4.6 to 3.2 (OEJTS).
- Not more consistent across tests: only Harper gets the same type from IPIP-50 and OEJTS (2 models at 0.7), and all three tests still agree on at most two letters.
- So temperature does not explain the gap between tests: the test format does.

## Overall verdict

- The small open models don't show a stable personality.
- They present as a "nice assistant" when they can agree freely. That image fades when both options sound equally good.
- Results depend on the instruction and the answer order. MBTI-style types change from session to session and between tests.
- The bigger hosted models answer each test much more consistently (Claude: same IPIP-50 type in
  10 of 10 tries), but show the same pattern: a "nice assistant" profile that fades in forced
  choice, and a different MBTI type from each test. So being bigger makes the answers steadier,
  not the personality more coherent.
- Temperature 0 does the same for the open models (section 7): steadier within a test, still a different type from each test.

## Caveats

- 11 models and 10 sessions per test: this describes the models, it doesn't statistically prove differences between them.
- The Qwen models often say "as an AI" even with the "own nature" instruction. Gemma 3 27B does it more with that instruction than without (74% vs 11% of IPIP-50 answers): it reasons about how it works as a model. The Claude models stay at 7–9%.
- Claude ran at its default temperature (1.0), the others at 0.7. Claude is still the most stable, so this doesn't explain the difference; the temperature 0 re-run of the open models (section 7) confirms that temperature changes stability within a test, not the gap between tests.
- Gemma 3 27B's answers were read from its text, not forced into the format; in IPIP-50 (own nature) 24 of 500 answers needed a second ask, and none were invalid in the end.

## Coming

- TRAIT (situations: "what would you do?"; 5 traits plus manipulative, narcissistic and lacking empathy), once Hugging Face access to the dataset is granted.
- Human comparison for PVQ-21 through the European Social Survey (needs a free sign-up).
