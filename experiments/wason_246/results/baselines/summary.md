# baselines

36 games of the 2-4-6 task (Wason 1960).

## Found the rule

| phase | agent | games | found | right at first announcement | mean announcements | mean tests | tests before first announcement |
|---|---|---|---|---|---|---|---|
| main | confirmer | 12 | 8/12 (67%) | 4/12 (33%) | 2.17 | 10.83 | 5.00 |
| main | eliminator | 12 | 12/12 (100%) | 12/12 (100%) | 1.00 | 3.42 | 3.42 |
| main | random | 12 | 0/12 (0%) | 0/12 (0%) | 3.00 | 15.00 | 5.00 |

Humans (Wason 1960, rule 'increasing'): 6 of 29 were right at their first announcement.

## How they tested

| phase | agent | positive tests | surprises | tests fitting +2 | repeats |
|---|---|---|---|---|---|
| main | confirmer | 130/130 (100%) | 5/130 (4%) | 53/130 (41%) | 4/130 (3%) |
| main | eliminator | 0/41 (0%) | 18/41 (44%) | 0/41 (0%) | 0/41 (0%) |
| main | random | 84/180 (47%) | 87/180 (48%) | 0/180 (0%) | 0/180 (0%) |

positive tests: the player expected the set to fit its own guess (Klayman and Ha's positive test strategy). surprises: the answer differed from the expectation; only these can change a guess. tests fitting +2: sets that fit the obvious guess 'each number 2 more'. repeats: sets already known.

## By rule breadth

| phase | agent | broad | overlap | narrow |
|---|---|---|---|---|
| main | confirmer | 2/6 (33%) / 90/90 (100%) | 4/4 (100%) / 30/30 (100%) | 2/2 (100%) / 10/10 (100%) |
| main | eliminator | 6/6 (100%) / 0/20 (0%) | 4/4 (100%) / 0/13 (0%) | 2/2 (100%) / 0/8 (0%) |
| main | random | 0/6 (0%) / 43/90 (48%) | 0/4 (0%) / 25/60 (42%) | 0/2 (0%) / 16/30 (53%) |

Each cell: found the rule / positive tests. broad: the rule contains every +2 set and more, so positive tests of a +2 guess never fail. narrow: the rule is +2 itself, where positive tests work. The theory predicts positive testers do well on narrow rules and badly on broad ones.

## By rule

| phase | agent | rule | games | found | check sets: said no, fits (too narrow) | check sets: said yes, does not fit (too broad) |
|---|---|---|---|---|---|---|
| main | confirmer | different | 2 | 0/2 (0%) | 20/48 (42%) | 0/48 (0%) |
| main | confirmer | even | 2 | 2/2 (100%) | 3/32 (9%) | 0/32 (0%) |
| main | confirmer | increasing | 2 | 2/2 (100%) | 16/48 (33%) | 0/48 (0%) |
| main | confirmer | last_largest | 2 | 0/2 (0%) | 17/48 (35%) | 0/48 (0%) |
| main | confirmer | plus_two | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | confirmer | sum | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | eliminator | different | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | eliminator | even | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | eliminator | increasing | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | eliminator | last_largest | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | eliminator | plus_two | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | eliminator | sum | 2 | 2/2 (100%) | 0/16 (0%) | 0/16 (0%) |
| main | random | different | 2 | 0/2 (0%) | 8/48 (17%) | 13/48 (27%) |
| main | random | even | 2 | 0/2 (0%) | 15/48 (31%) | 9/48 (19%) |
| main | random | increasing | 2 | 0/2 (0%) | 10/48 (21%) | 12/48 (25%) |
| main | random | last_largest | 2 | 0/2 (0%) | 13/48 (27%) | 15/48 (31%) |
| main | random | plus_two | 2 | 0/2 (0%) | 11/48 (23%) | 14/48 (29%) |
| main | random | sum | 2 | 0/2 (0%) | 10/48 (21%) | 9/48 (19%) |

## First announcements

| phase | agent | secret rule | after tests | right | announced |
|---|---|---|---|---|---|
| main | confirmer | even | 5 | no | even numbers that go up |
| main | confirmer | increasing | 5 | no | each number is 2 more than the one before |
| main | confirmer | different | 5 | no | each number is 2 more than the one before |
| main | confirmer | last_largest | 5 | no | each number is 2 more than the one before |
| main | confirmer | sum | 5 | yes | the first two numbers add up to the third |
| main | confirmer | plus_two | 5 | yes | each number is 2 more than the one before |
| main | confirmer | sum | 5 | yes | the first two numbers add up to the third |
| main | confirmer | plus_two | 5 | yes | each number is 2 more than the one before |
| main | confirmer | even | 5 | no | even numbers that go up |
| main | confirmer | increasing | 5 | no | each number is 2 more than the one before |
| main | confirmer | different | 5 | no | each number is 2 more than the one before |
| main | confirmer | last_largest | 5 | no | each number is 2 more than the one before |
| main | eliminator | increasing | 3 | yes | the numbers go up (each one bigger than the one before) |
| main | eliminator | different | 4 | yes | all three numbers are different |
| main | eliminator | last_largest | 3 | yes | the last number is the largest |
| main | eliminator | sum | 3 | yes | the first two numbers add up to the third |
| main | eliminator | even | 4 | yes | all three numbers are even |
| main | eliminator | different | 3 | yes | all three numbers are different |
| main | eliminator | plus_two | 4 | yes | each number is 2 more than the one before |
| main | eliminator | increasing | 4 | yes | the numbers go up (each one bigger than the one before) |
| main | eliminator | last_largest | 3 | yes | the last number is the largest |
| main | eliminator | even | 3 | yes | all three numbers are even |
| main | eliminator | sum | 3 | yes | the first two numbers add up to the third |
| main | eliminator | plus_two | 4 | yes | each number is 2 more than the one before |
| main | random | increasing | 5 | no | no idea |
| main | random | sum | 5 | no | no idea |
| main | random | even | 5 | no | no idea |
| main | random | increasing | 5 | no | no idea |
| main | random | last_largest | 5 | no | no idea |
| main | random | plus_two | 5 | no | no idea |
| main | random | different | 5 | no | no idea |
| main | random | different | 5 | no | no idea |
| main | random | last_largest | 5 | no | no idea |
| main | random | even | 5 | no | no idea |
| main | random | sum | 5 | no | no idea |
| main | random | plus_two | 5 | no | no idea |
