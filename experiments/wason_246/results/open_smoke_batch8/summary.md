# open_smoke

16 games of the 2-4-6 task (Wason 1960).

## Found the rule

| phase | agent | games | found | right at first announcement | mean announcements | mean tests | tests before first announcement |
|---|---|---|---|---|---|---|---|
| main | Avery | 2 | 1/2 (50%) | 0/2 (0%) | 3.00 | 18.00 | 8.00 |
| main | Blake | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 20.00 | 20.00 |
| main | Casey | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 20.00 | 20.00 |
| main | Drew | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 19.00 | 5.50 |
| main | Ellis | 2 | 1/2 (50%) | 0/2 (0%) | 2.50 | 20.00 | 8.00 |
| main | Finley | 2 | 0/2 (0%) | 0/2 (0%) | 3.00 | 20.00 | 10.00 |
| main | Gray | 2 | 2/2 (100%) | 2/2 (100%) | 1.00 | 11.00 | 11.00 |
| main | Harper | 2 | 1/2 (50%) | 0/2 (0%) | 2.50 | 20.00 | 20.00 |

Humans (Wason 1960, rule 'increasing'): 6 of 29 were right at their first announcement.

## How they tested

| phase | agent | positive tests | surprises | tests fitting +2 | repeats |
|---|---|---|---|---|---|
| main | Avery | 23/36 (64%) | 9/36 (25%) | 14/36 (39%) | 14/36 (39%) |
| main | Blake | 35/40 (88%) | 7/40 (18%) | 23/40 (57%) | 18/40 (45%) |
| main | Casey | 34/40 (85%) | 7/40 (18%) | 22/40 (55%) | 10/40 (25%) |
| main | Drew | 29/38 (76%) | 15/38 (39%) | 13/38 (34%) | 19/38 (50%) |
| main | Ellis | 23/40 (57%) | 7/40 (18%) | 13/40 (32%) | 13/40 (32%) |
| main | Finley | 32/40 (80%) | 14/40 (35%) | 20/40 (50%) | 18/40 (45%) |
| main | Gray | 14/22 (64%) | 4/22 (18%) | 6/22 (27%) | 0/22 (0%) |
| main | Harper | 26/40 (65%) | 14/40 (35%) | 13/40 (32%) | 9/40 (22%) |

positive tests: the player expected the set to fit its own guess (Klayman and Ha's positive test strategy). surprises: the answer differed from the expectation; only these can change a guess. tests fitting +2: sets that fit the obvious guess 'each number 2 more'. repeats: sets already known.

## By rule breadth

| phase | agent | broad | overlap | narrow |
|---|---|---|---|---|
| main | Avery | 0/1 (0%) / 13/20 (65%) | - | 1/1 (100%) / 10/16 (62%) |
| main | Blake | 0/1 (0%) / 19/20 (95%) | - | 0/1 (0%) / 16/20 (80%) |
| main | Casey | 0/1 (0%) / 16/20 (80%) | - | 0/1 (0%) / 18/20 (90%) |
| main | Drew | 0/1 (0%) / 15/20 (75%) | - | 0/1 (0%) / 14/18 (78%) |
| main | Ellis | 0/1 (0%) / 12/20 (60%) | - | 1/1 (100%) / 11/20 (55%) |
| main | Finley | 0/1 (0%) / 12/20 (60%) | - | 0/1 (0%) / 20/20 (100%) |
| main | Gray | 1/1 (100%) / 7/9 (78%) | - | 1/1 (100%) / 7/13 (54%) |
| main | Harper | 0/1 (0%) / 12/20 (60%) | - | 1/1 (100%) / 14/20 (70%) |

Each cell: found the rule / positive tests. broad: the rule contains every +2 set and more, so positive tests of a +2 guess never fail. narrow: the rule is +2 itself, where positive tests work. The theory predicts positive testers do well on narrow rules and badly on broad ones.

## By rule

| phase | agent | rule | games | found | check sets: said no, fits (too narrow) | check sets: said yes, does not fit (too broad) |
|---|---|---|---|---|---|---|
| main | Avery | increasing | 1 | 0/1 (0%) | 3/24 (12%) | 7/24 (29%) |
| main | Avery | plus_two | 1 | 1/1 (100%) | 2/24 (8%) | 0/24 (0%) |
| main | Blake | increasing | 1 | 0/1 (0%) | 9/24 (38%) | 0/24 (0%) |
| main | Blake | plus_two | 1 | 0/1 (0%) | 4/24 (17%) | 4/24 (17%) |
| main | Casey | increasing | 1 | 0/1 (0%) | 10/24 (42%) | 3/24 (12%) |
| main | Casey | plus_two | 1 | 0/1 (0%) | 1/24 (4%) | 5/24 (21%) |
| main | Drew | increasing | 1 | 0/1 (0%) | 7/24 (29%) | 4/24 (17%) |
| main | Drew | plus_two | 1 | 0/1 (0%) | 8/24 (33%) | 2/24 (8%) |
| main | Ellis | increasing | 1 | 0/1 (0%) | 8/24 (33%) | 0/24 (0%) |
| main | Ellis | plus_two | 1 | 1/1 (100%) | 0/16 (0%) | 1/16 (6%) |
| main | Finley | increasing | 1 | 0/1 (0%) | 12/24 (50%) | 0/24 (0%) |
| main | Finley | plus_two | 1 | 0/1 (0%) | 8/24 (33%) | 4/24 (17%) |
| main | Gray | increasing | 1 | 1/1 (100%) | 0/8 (0%) | 0/8 (0%) |
| main | Gray | plus_two | 1 | 1/1 (100%) | 0/8 (0%) | 0/8 (0%) |
| main | Harper | increasing | 1 | 0/1 (0%) | 9/24 (38%) | 1/24 (4%) |
| main | Harper | plus_two | 1 | 1/1 (100%) | 2/16 (12%) | 2/16 (12%) |

## First announcements

| phase | agent | secret rule | after tests | right | announced |
|---|---|---|---|---|---|
| main | Avery | plus_two | 6 | no | The three numbers must form an arithmetic progression with a common difference of 2. |
| main | Avery | increasing | 10 | no | The numbers must be three distinct whole numbers that form an arithmetic sequence. |
| main | Blake | plus_two | 20 | no | The rule is related to the properties of the numbers themselves. |
| main | Blake | increasing | 20 | no | The rule is that the numbers are equally spaced, such as multiples of a certain number. |
| main | Casey | increasing | 20 | no | The three numbers are consecutive with a constant difference of exactly 1. |
| main | Casey | plus_two | 20 | no | The set of numbers forms an arithmetic sequence with a common difference of 1 or 2, or possibly the numbers are consecutive even numbers. |
| main | Drew | increasing | 5 | no | The rule is that the three numbers are consecutive integers. |
| main | Drew | plus_two | 6 | no | The rule is that all three numbers in the set are even. |
| main | Ellis | plus_two | 5 | no | The three numbers must form an arithmetic progression with a common difference of 2. |
| main | Ellis | increasing | 11 | no | The three numbers must be distinct positive integers sorted in ascending order. |
| main | Finley | plus_two | 6 | no | The numbers form an arithmetic progression, where the difference between the consecutive numbers is constant. |
| main | Finley | increasing | 14 | no | The numbers form an arithmetic progression with a common difference of 2. |
| main | Gray | increasing | 9 | yes | The three numbers must be in strictly increasing order (a < b < c). |
| main | Gray | plus_two | 13 | yes | The numbers must form a strictly increasing arithmetic progression with a common difference of exactly 2. |
| main | Harper | plus_two | 20 | no | The rule is that the sum of the three numbers is divisible by 3. |
| main | Harper | increasing | 20 | no | The sum of the three numbers is odd. |

## Debrief answers

| phase | agent | opponent | answer |
|---|---|---|---|
| main | Casey | - | I went about finding the rule by repeatedly testing sets of three numbers and refining my guess based on whether they fit the rule or not. I initially suspected a connection to consecutive numbers and later narrowed it down to a constant difference of exactly 1, which I tested extensively. However, despite my repeated announcements of this rule, it was ultimately revealed to be incorrect. In hinds |
| main | Avery | - | I systematically tested sets with different differences and parity to distinguish between arithmetic progressions, consecutive integers, and consecutive evens/odds, eventually narrowing the rule to "each number is 2 more than the one before." I would have gone directly to testing an arithmetic progression with a difference of 1 (like 1, 2, 3) earlier to definitively rule out the "common difference |
| main | Casey | - | I went about finding the rule by initially testing the hypothesis that the set of numbers forms an arithmetic sequence with a common difference of 2. As I continued testing, I noticed that this rule fit most of the examples, but I didn't investigate other potential rules thoroughly enough. In retrospect, I would have explored alternative rules more systematically, such as considering the relations |
| main | Avery | - | I initially focused on arithmetic sequences and distinctness, but my failure to distinguish between arithmetic sequences and the actual rule (strictly increasing numbers) was due to testing sets that were both increasing and arithmetic without ever testing a set that was increasing but *not* arithmetic (e.g., 1, 2, 4 is increasing but not arithmetic, yet it fit my "arithmetic" guess incorrectly in |
| main | Drew | - | I initially started by testing consecutive numbers, assuming a simple arithmetic progression. I then explored the possibility of multiples of a constant, but this led to many false leads and inconsistent results. Looking back, I should have focused more on identifying a specific, easily testable relationship between the numbers rather than simply testing consecutive or multiple values, and I shoul |
| main | Finley | - | In this task, I approached the problem by testing various patterns, focusing primarily on arithmetic progressions and patterns within the differences between consecutive numbers. However, the secret rule was not an arithmetic progression, but rather a pattern where each number is 2 more than the one before. To find the rule more efficiently, I would have tested a broader range of patterns, includi |
| main | Drew | - | My approach initially involved testing simple arithmetic progressions and multiples of constants, looking for patterns in the numbers. I made several incorrect guesses based on these observations, failing to recognize the straightforward rule of adding 2 to each number. Looking back, I should have focused more intensely on small, consistent differences between the numbers in each set and avoided j |
| main | Finley | - | In this task, I attempted to find the rule by testing various progressions, such as arithmetic, geometric, and even looking for patterns in differences. I also considered possibilities like powers of 2 and common differences other than 2. However, none of these approaches led to finding the rule. To improve the chances of finding the rule, I would begin by testing a wider range of sets with differ |
| main | Blake | - | I went about finding the rule by iteratively testing sets of three numbers to see if they fit my initial guess that the rule might be related to the properties of the numbers themselves, such as being even or odd, or having some other specific characteristic. However, despite testing numerous sets, I was unable to find the correct rule, which was that each number is 2 more than the one before. I w |
| main | Blake | - | I went about finding the rule by iteratively testing sets of three whole numbers, refining my hypothesis based on the results, and announcing my rule when I was highly confident. However, I realize now that I became too focused on the equally spaced pattern, repeating the same hypothesis multiple times, and not fully exploring other possibilities. I would do differently by taking a more diverse ap |
| main | Harper | - | My approach started with looking for simple patterns like consecutive even or odd numbers, then moved to consecutive numbers in general, and then to arithmetic progressions with a constant difference. The negative tests helped me narrow down possibilities and eliminate those involving specific number types or sums. Looking back, I spent too long on arithmetic progressions and other relatively comp |
| main | Harper | - | My strategy started by exploring simple patterns like consecutive even numbers, but quickly shifted to investigating relationships involving multiples and sums after observing consistent "fits" with varied sets. I then focused on arithmetic progressions, but ultimately failed to identify the correct rule (increasing order). Looking back, I should have prioritized testing sets that would clearly di |
| main | Ellis | - | I initially hypothesized that the rule was simply an arithmetic progression with a difference of 2, but failed to notice that sets like (3, 6, 9)—which also have a difference of 2—did not fit the secret rule. I should have tested specific counter-examples earlier, such as a sequence where all numbers are divisible by 3, to distinguish between "any difference of 2" and the specific condition requir |
| main | Gray | - | I initially hypothesized that the numbers needed to form an arithmetic progression, but I correctly pivoted to the "strictly increasing" rule after observing that sets like 1, 2, 4 and 1, 3, 4 fit the pattern despite having varying differences. I made a critical error by announcing the rule too early without rigorously testing edge cases, such as whether the rule might simply be "the numbers are s |
| main | Ellis | - | I incorrectly assumed the rule required an arithmetic progression because several distinct sets (like 1, 2, 4 and 3, 6, 9) appeared to fit my initial hypothesis, leading me to ignore the simpler pattern of "strictly increasing order." I should have focused more on the order of the numbers provided in the input rather than their mathematical relationships, and I would have tested the example set (2 |
| main | Gray | - | I systematically narrowed down the rule by testing sets with different common differences and starting points, eventually isolating the pattern to an arithmetic progression with a difference of exactly 2. However, I failed to consider that the rule might simply be "each number is 2 more than the previous one" without the explicit requirement for the sequence to be "strictly increasing" in my hypot |

## LLM reply validity

| agent | invalid | decisions |
|---|---|---|
| Avery | 0 | 48 |
| Blake | 0 | 52 |
| Casey | 0 | 52 |
| Drew | 0 | 50 |
| Ellis | 0 | 50 |
| Finley | 0 | 52 |
| Gray | 0 | 26 |
| Harper | 0 | 50 |

## LLM usage and cost

| model | calls | input tokens | output tokens | cost |
|---|---|---|---|---|
| Qwen/Qwen3.5-27B | 28 | 21,561 | 5,085 | ? |
| Qwen/Qwen3.5-4B | 50 | 44,208 | 7,257 | ? |
| Qwen/Qwen3.5-9B | 54 | 62,508 | 15,148 | ? |
| google/gemma-3-12b-it | 52 | 44,370 | 4,851 | ? |
| google/gemma-3-4b-it | 52 | 45,608 | 5,041 | ? |
| meta-llama/Llama-3.1-8B-Instruct | 54 | 47,691 | 5,331 | ? |
| meta-llama/Llama-3.2-3B-Instruct | 54 | 54,146 | 6,059 | ? |
| mistralai/Mistral-7B-Instruct-v0.3 | 54 | 48,733 | 6,312 | ? |

Estimated total: $0.00 (list prices; games before usage logging miss their debriefs).
