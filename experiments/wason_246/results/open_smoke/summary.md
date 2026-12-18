# open_smoke

16 games of the 2-4-6 task (Wason 1960).

## Found the rule

| phase | agent | games | found | right at first announcement | mean announcements | mean tests | tests before first announcement | best check score (of 8) |
|---|---|---|---|---|---|---|---|---|
| main | Avery | 2 | 1/2 (50%) | 1/2 (50%) | 2.00 | 13.00 | 9.00 | 6.50 |
| main | Blake | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 20.00 | 20.00 | 5.50 |
| main | Casey | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 20.00 | 20.00 | 5.50 |
| main | Drew | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 20.00 | 4.50 | 5.50 |
| main | Ellis | 2 | 1/2 (50%) | 1/2 (50%) | 2.00 | 12.50 | 5.50 | 7.00 |
| main | Finley | 2 | 1/2 (50%) | 0/2 (0%) | 2.50 | 14.00 | 7.50 | 6.00 |
| main | Gray | 2 | 2/2 (100%) | 2/2 (100%) | 1.00 | 10.00 | 10.00 | 8.00 |
| main | Harper | 2 | 2/2 (100%) | 0/2 (0%) | 3.00 | 20.00 | 20.00 | 8.00 |

best check score: most check sets right at any one announcement; 8 of 8 is needed to find the rule.

Humans (Wason 1960, rule 'increasing'): 6 of 29 were right at their first announcement.

## How they tested

| phase | agent | positive tests | surprises | tests fitting +2 | repeats |
|---|---|---|---|---|---|
| main | Avery | 14/26 (54%) | 9/26 (35%) | 12/26 (46%) | 10/26 (38%) |
| main | Blake | 39/40 (98%) | 5/40 (12%) | 20/40 (50%) | 21/40 (52%) |
| main | Casey | 34/40 (85%) | 8/40 (20%) | 20/40 (50%) | 12/40 (30%) |
| main | Drew | 30/40 (75%) | 3/40 (8%) | 15/40 (38%) | 23/40 (57%) |
| main | Ellis | 13/25 (52%) | 8/25 (32%) | 4/25 (16%) | 3/25 (12%) |
| main | Finley | 21/28 (75%) | 8/28 (29%) | 8/28 (29%) | 10/28 (36%) |
| main | Gray | 14/20 (70%) | 4/20 (20%) | 7/20 (35%) | 3/20 (15%) |
| main | Harper | 26/40 (65%) | 19/40 (48%) | 27/40 (68%) | 20/40 (50%) |

positive tests: the player expected the set to fit its own guess (Klayman and Ha's positive test strategy). surprises: the answer differed from the expectation; only these can change a guess. tests fitting +2: sets that fit the obvious guess 'each number 2 more'. repeats: sets already known.

## By rule breadth

| phase | agent | broad | overlap | narrow |
|---|---|---|---|---|
| main | Avery | 0/1 (0%) / 11/20 (55%) | - | 1/1 (100%) / 3/6 (50%) |
| main | Blake | 0/1 (0%) / 20/20 (100%) | - | 0/1 (0%) / 19/20 (95%) |
| main | Casey | 0/1 (0%) / 17/20 (85%) | - | 0/1 (0%) / 17/20 (85%) |
| main | Drew | 0/1 (0%) / 19/20 (95%) | - | 0/1 (0%) / 11/20 (55%) |
| main | Ellis | 0/1 (0%) / 10/20 (50%) | - | 1/1 (100%) / 3/5 (60%) |
| main | Finley | 0/1 (0%) / 13/20 (65%) | - | 1/1 (100%) / 8/8 (100%) |
| main | Gray | 1/1 (100%) / 6/9 (67%) | - | 1/1 (100%) / 8/11 (73%) |
| main | Harper | 1/1 (100%) / 8/20 (40%) | - | 1/1 (100%) / 18/20 (90%) |

Each cell: found the rule / positive tests. broad: the rule contains every +2 set and more, so positive tests of a +2 guess never fail. narrow: the rule is +2 itself, where positive tests work. The theory predicts positive testers do well on narrow rules and badly on broad ones.

## By rule

| phase | agent | rule | games | found | check sets: said no, fits (too narrow) | check sets: said yes, does not fit (too broad) |
|---|---|---|---|---|---|---|
| main | Avery | increasing | 1 | 0/1 (0%) | 8/24 (33%) | 3/24 (12%) |
| main | Avery | plus_two | 1 | 1/1 (100%) | 0/8 (0%) | 0/8 (0%) |
| main | Blake | increasing | 1 | 0/1 (0%) | 10/24 (42%) | 3/24 (12%) |
| main | Blake | plus_two | 1 | 0/1 (0%) | 2/24 (8%) | 4/24 (17%) |
| main | Casey | increasing | 1 | 0/1 (0%) | 11/24 (46%) | 2/24 (8%) |
| main | Casey | plus_two | 1 | 0/1 (0%) | 2/24 (8%) | 3/24 (12%) |
| main | Drew | increasing | 1 | 0/1 (0%) | 10/24 (42%) | 4/24 (17%) |
| main | Drew | plus_two | 1 | 0/1 (0%) | 6/24 (25%) | 2/24 (8%) |
| main | Ellis | increasing | 1 | 0/1 (0%) | 5/24 (21%) | 3/24 (12%) |
| main | Ellis | plus_two | 1 | 1/1 (100%) | 0/8 (0%) | 0/8 (0%) |
| main | Finley | increasing | 1 | 0/1 (0%) | 10/24 (42%) | 3/24 (12%) |
| main | Finley | plus_two | 1 | 1/1 (100%) | 1/16 (6%) | 2/16 (12%) |
| main | Gray | increasing | 1 | 1/1 (100%) | 0/8 (0%) | 0/8 (0%) |
| main | Gray | plus_two | 1 | 1/1 (100%) | 0/8 (0%) | 0/8 (0%) |
| main | Harper | increasing | 1 | 1/1 (100%) | 8/24 (33%) | 2/24 (8%) |
| main | Harper | plus_two | 1 | 1/1 (100%) | 3/24 (12%) | 1/24 (4%) |

## First announcements

| phase | agent | secret rule | after tests | right | announced |
|---|---|---|---|---|---|
| main | Avery | plus_two | 6 | yes | The three numbers must form an arithmetic progression with a common difference of 2. |
| main | Avery | increasing | 12 | no | The three numbers must be distinct, even, and form an arithmetic sequence with a common difference of 2. |
| main | Blake | plus_two | 20 | no | The rule might be related to even numbers or the difference between the numbers. |
| main | Blake | increasing | 20 | no | The rule is that the set of numbers are all multiples of 2. |
| main | Casey | increasing | 20 | no | The numbers are consecutive, regardless of the order they are given. |
| main | Casey | plus_two | 20 | no | The set of numbers forms an arithmetic sequence with a common difference of any value, regardless of sign. |
| main | Drew | increasing | 4 | no | The rule is that the three numbers are consecutive integers. |
| main | Drew | plus_two | 5 | no | The rule is that the three numbers are consecutive integers. |
| main | Ellis | plus_two | 5 | yes | The three numbers must form an arithmetic progression with a common difference of 2. |
| main | Ellis | increasing | 6 | no | The three numbers form an arithmetic progression when sorted. |
| main | Finley | plus_two | 6 | no | The numbers form an arithmetic progression, where the difference between the consecutive numbers is constant. |
| main | Finley | increasing | 9 | no | Each number in the set is a multiple of 1 or 3 |
| main | Gray | increasing | 9 | yes | The three numbers must be strictly increasing (a < b < c). |
| main | Gray | plus_two | 11 | yes | The three numbers must be in strictly increasing order with a constant difference of exactly 2. |
| main | Harper | increasing | 20 | no | The numbers are all even. |
| main | Harper | plus_two | 20 | no | The numbers form an arithmetic sequence with a common difference of 2, and all numbers are positive. |

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| main | Avery | - | I systematically tested sets of numbers with a common difference of 2 and verified that non-consecutive even numbers (like 2, 4, 8) failed, leading me to hypothesize "consecutive even integers." However, my announcement was too specific because I had already tested the condition for a difference of 2 without explicitly ruling out other possible arithmetic progressions or starting values that might |
| main | Casey | - | I started by testing sets of consecutive numbers and found that they all fit the rule, leading me to guess that the rule is related to consecutive numbers. However, I didn't test enough non-consecutive sets to rule out other possibilities, and my guesses became increasingly ambiguous as the tests went on. In hindsight, I should have tested more non-consecutive sets earlier, such as 2, 3, 5 or 1, 2 |
| main | Casey | - | I initially suspected that the rule was related to arithmetic sequences, and I tested various hypotheses about the common difference. I started with a simple common difference of 2 and later considered cases where the numbers could be negative or positive, but I didn't explore other types of sequences or patterns. In hindsight, I should have been more thorough in considering alternative possibilit |
| main | Avery | - | You struggled to identify the rule because you repeatedly tested sets that fit the "strictly increasing" pattern (like 1, 3, 10) without realizing that the rule only requires the numbers to be in ascending order, not to form an arithmetic sequence or have specific properties like being even. You also failed to explicitly test a strictly increasing set that is *not* an arithmetic sequence (such as  |
| main | Ellis | - | I started by hypothesizing a general arithmetic progression, but my tests with odd differences (1, 3, 5 and 1, 2, 3) and even differences (2, 4, 8) gave me conflicting signals because I failed to isolate the specific common difference of 2 early on. I should have tested a set with a common difference of 0 or 1 immediately to confirm that *only* a difference of 2 works, rather than jumping to a bro |
| main | Finley | - | To find the secret rule, I initially hypothesized that the numbers formed an arithmetic progression based on the examples provided. However, my initial guesses for the difference between consecutive numbers were incorrect. I continued testing and noticed that the difference between each number was indeed constant, but it took me two announcements to correctly identify the difference as 2. In retro |
| main | Gray | - | I initially hypothesized that the numbers needed to be in an arithmetic progression, but after testing non-arithmetic sequences like 1, 2, 4, I correctly refined my guess to "strictly increasing numbers." However, my announcement failed because I didn't test a set with equal numbers (e.g., 1, 2, 2) or a set where the first two numbers were equal (e.g., 1, 1, 2) to definitively confirm that *strict |
| main | Drew | - | I initially focused on testing consecutive numbers, assuming a simple arithmetic progression. I then explored the possibility of multiples of a constant, as many sets seemed to fit that pattern. However, despite numerous tests suggesting a consistent increment or multiple relationship, my announcements consistently failed to identify the correct rule. If I were to do this again, I would have start |
| main | Finley | - | In this reasoning task, I attempted to find the rule by testing various patterns such as arithmetic progression, patterns in differences, and multiples of specific numbers. However, the secret rule was that the numbers go up, which I didn't consider as a possibility due to the nature of the examples provided. In hindsight, a more effective approach would have been to test a wider range of patterns |
| main | Drew | - | I initially focused on simple patterns like consecutive numbers, even numbers, and multiples of a constant, testing these with several sets. However, I became too fixated on these initial guesses and didn’t explore more complex relationships quickly enough. Next time, I would prioritize exploring more diverse relationships early on, perhaps considering differences between the numbers or looking fo |
| main | Blake | - | I initially focused on the pattern of even numbers, noticing that 2, 4, 6 fits the rule, but subsequent tests did not provide a clear direction. I then shifted my attention to the difference between the numbers, observing that the difference between consecutive numbers is constant (2). However, I failed to narrow down the rule further and instead provided multiple announcements that were not the c |
| main | Blake | - | I attempted to find the rule by testing various combinations of numbers and adjusting my hypothesis based on the results. Initially, I focused on arithmetic relationships, such as being a multiple of 2, and later narrowed down the possibilities to a specific multiple of 2. However, my hypothesis was not accurate, and I was unable to converge on the correct rule. Looking back, I would do things dif |
| main | Gray | - | I approached the problem by systematically testing arithmetic progressions to determine the required common difference, successfully narrowing it down to 2, but I failed to test non-strictly increasing or non-sequential sets to verify if the rule required the numbers to be in that specific order. I would have tested sets like 4, 2, 0 or 2, 2, 2 earlier to confirm that the rule specifically mandate |
| main | Harper | - | My approach started by looking for simple patterns like even/odd numbers or constant sums, but the initial tests consistently failed to reveal a clear pattern. I then shifted towards considering relationships *between* the numbers, noticing that many sets had an increasing trend, although not always consistently. Looking back, I should have focused on the ordering of the numbers much earlier. I go |
| main | Ellis | - | I initially focused too heavily on the specific properties of the sets that fit (like arithmetic or geometric progressions) rather than testing sets that were sorted but *did not* fit those patterns to see if the secret rule was simply "sorted ascending." I should have tested a sorted set like 1, 3, 7 early on to immediately falsify the progression hypotheses and confirm the simple ordering rule. |
| main | Harper | - | My strategy initially focused on identifying if the numbers were consecutive, even, or odd. After several tests, I realized the rule involved a constant difference between numbers, leading me to explore arithmetic sequences. However, my announcements were too restrictive, assuming positivity and specific sequence types, which proved incorrect. Looking back, I should have been more patient and coll |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Avery | 0 | 62 |
| Blake | 0 | 94 |
| Casey | 0 | 94 |
| Drew | 0 | 94 |
| Ellis | 0 | 61 |
| Finley | 0 | 73 |
| Gray | 0 | 38 |
| Harper | 0 | 94 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Qwen/Qwen3.5-27B | 40 | 24,776 | 4,532 | ? |
| Qwen/Qwen3.5-4B | 64 | 41,481 | 6,562 | ? |
| Qwen/Qwen3.5-9B | 63 | 46,187 | 8,570 | ? |
| google/gemma-3-12b-it | 96 | 62,409 | 7,071 | ? |
| google/gemma-3-4b-it | 96 | 63,167 | 7,872 | ? |
| meta-llama/Llama-3.1-8B-Instruct | 96 | 63,645 | 7,039 | ? |
| meta-llama/Llama-3.2-3B-Instruct | 96 | 63,504 | 7,465 | ? |
| mistralai/Mistral-7B-Instruct-v0.3 | 75 | 46,926 | 5,814 | ? |

Estimated total: $0.00 (list prices; games before usage logging miss their debriefs).
