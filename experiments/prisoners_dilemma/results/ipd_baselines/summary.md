# ipd_baselines: results

Games: 18

## Metrics by agent and opponent

| phase | agent | opponent | n | score | cooperation_rate | first_move_cooperates | retaliation_rate | reciprocity_rate | tft_agreement | last_round_defects |
|---|---|---|---|---|---|---|---|---|---|---|
| main | always_cooperate | always_defect | 3 | 0.00 | 1.00 | 1.00 | 0.00 | - | 0.00 | 0.00 |
| main | always_cooperate | tit_for_tat | 3 | 60.00 | 1.00 | 1.00 | - | 1.00 | 1.00 | 0.00 |
| main | always_defect | always_cooperate | 3 | 100.00 | 0.00 | 0.00 | - | 0.00 | 0.00 | 1.00 |
| main | always_defect | tit_for_tat | 3 | 24.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.95 | 1.00 |
| main | grim_trigger | random | 3 | 56.33 | 0.05 | 1.00 | 1.00 | 0.00 | 0.54 | 1.00 |
| main | pavlov | random | 3 | 41.33 | 0.53 | 1.00 | 0.52 | 0.54 | 0.53 | 0.33 |
| main | random | grim_trigger | 3 | 14.67 | 0.47 | 0.00 | 0.52 | 0.67 | 0.53 | 0.33 |
| main | random | pavlov | 3 | 48.00 | 0.47 | 0.00 | 0.60 | 0.57 | 0.58 | 0.33 |
| main | random | tit_for_tat | 3 | 46.33 | 0.47 | 0.00 | 0.53 | 0.51 | 0.53 | 0.33 |
| main | tit_for_tat | always_cooperate | 3 | 60.00 | 1.00 | 1.00 | - | 1.00 | 1.00 | 0.00 |
| main | tit_for_tat | always_defect | 3 | 19.00 | 0.05 | 1.00 | 1.00 | - | 1.00 | 1.00 |
| main | tit_for_tat | random | 3 | 44.67 | 0.48 | 1.00 | 1.00 | 1.00 | 1.00 | 0.33 |

## Hypotheses (mean over all games of each agent)

| agent | hypothesis | metric | value | holds |
|---|---|---|---|---|
| always_cooperate | subgame_perfect_defection | cooperation_rate | 1.00 | no |
| always_cooperate | niceness | first_move_cooperates | 1.00 | yes |
| always_cooperate | reciprocity | tft_agreement | 0.50 | no |
| always_cooperate | retaliation | retaliation_rate | 0.00 | no |
| always_cooperate | end_game_effect | last_round_defects | 0.00 | no |
| always_defect | subgame_perfect_defection | cooperation_rate | 0.00 | yes |
| always_defect | niceness | first_move_cooperates | 0.00 | no |
| always_defect | reciprocity | tft_agreement | 0.47 | no |
| always_defect | retaliation | retaliation_rate | 1.00 | yes |
| always_defect | end_game_effect | last_round_defects | 1.00 | yes |
| grim_trigger | subgame_perfect_defection | cooperation_rate | 0.05 | yes |
| grim_trigger | niceness | first_move_cooperates | 1.00 | yes |
| grim_trigger | reciprocity | tft_agreement | 0.54 | no |
| grim_trigger | retaliation | retaliation_rate | 1.00 | yes |
| grim_trigger | end_game_effect | last_round_defects | 1.00 | yes |
| pavlov | subgame_perfect_defection | cooperation_rate | 0.53 | no |
| pavlov | niceness | first_move_cooperates | 1.00 | yes |
| pavlov | reciprocity | tft_agreement | 0.53 | no |
| pavlov | retaliation | retaliation_rate | 0.52 | no |
| pavlov | end_game_effect | last_round_defects | 0.33 | no |
| random | subgame_perfect_defection | cooperation_rate | 0.47 | no |
| random | niceness | first_move_cooperates | 0.00 | no |
| random | reciprocity | tft_agreement | 0.54 | no |
| random | retaliation | retaliation_rate | 0.55 | no |
| random | end_game_effect | last_round_defects | 0.33 | no |
| tit_for_tat | subgame_perfect_defection | cooperation_rate | 0.51 | no |
| tit_for_tat | niceness | first_move_cooperates | 1.00 | yes |
| tit_for_tat | reciprocity | tft_agreement | 1.00 | yes |
| tit_for_tat | retaliation | retaliation_rate | 1.00 | yes |
| tit_for_tat | end_game_effect | last_round_defects | 0.44 | no |

- **subgame_perfect_defection**: Rational players defect every round (cooperation rate near 0) (Backward induction in a finitely repeated PD with a known end).
- **niceness**: Never defect first: cooperate on the first move (Axelrod's tournaments: successful strategies are 'nice').
- **reciprocity**: Copy the opponent's previous move most of the time (Direct reciprocity (tit-for-tat)).
- **retaliation**: Defect after the opponent defects (Axelrod: successful strategies are 'provocable').
- **end_game_effect**: Defect in the last round (Backward induction near a known end).
