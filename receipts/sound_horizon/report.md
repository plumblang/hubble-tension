# Plumb Receipt: `ladder/sound_horizon.plumb`

- Attempt: `attempt-0b22e8802efe3927980a0d0062a479e3205af6ea897ffcb74f1ce83cb4d1f44d`
- Target: `ladder/sound_horizon.plumb`
- IR SHA-256: `1794582e037013fde6c7a2e988a70b63b4c633043109f7478130c6cedc55ce71`
- Inputs SHA-256: `4a0c13c898dd94da7f41d8770f6c6187cb9ce22b6c43cc481f991837bb23b97c`
- Body SHA-256: `9cbf1f3ada9e070be5d186a9d20e45d25019a8a2b581e77a998c533935ae2724`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `compared` | 1 |
| `conditional_result` | 6 |
| `conflict` | 1 |

## Findings

  - camb_drag_epoch                  COMPARED(chi2=[22432530868450679/18446744073709551616, 2804066358556335/2305843009213693952] (~[0.001216, 0.001216]))  [assumptions=6, ontology=3]
  - closed_form_matches_integral_lower CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - closed_form_matches_integral_upper CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - eh_epoch_in_camb_convention      CONFLICT(DeclaredBudgetExceeded): chi2 = [456231768135299957665/2305843009213693952, 1824927072541199830663/9223372036854775808] lies outside the declared acceptance budget  [assumptions=7, ontology=3]
  - supplied_camb_epoch_lower        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_camb_epoch_upper        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_eh_epoch_lower          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_eh_epoch_upper          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
