# Plumb Receipt: `ladder/sound_horizon.plumb`

- Attempt: `attempt-0cfeba4e912c8d9c5ab644f21dfc221e3a82b058de663da7064c76b966834d25`
- Target: `ladder/sound_horizon.plumb`
- IR SHA-256: `31261a9ced36fe19018c9b93dbb63ee9452898bd84eeec17d91ebffdfd7ac51e`
- Inputs SHA-256: `53a51de997adac9e08642b6720625d6c5501748890fedb5094c14e8d54e60b50`
- Body SHA-256: `2b659009a09c15565c1883d2558e8a367ba7a26719ebc1c0f90508e24c2fe11d`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 8 |
| `compared` | 1 |
| `conditional_result` | 6 |
| `conflict` | 1 |

## Findings

  - camb_drag_epoch                  COMPARED(chi2=[22432530868450679/18446744073709551616, 2804066358556335/2305843009213693952] (~[0.001216, 0.001216]))  [assumptions=7, ontology=4]
  - closed_form_matches_integral_lower CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - closed_form_matches_integral_upper CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - eh_epoch_in_camb_convention      CONFLICT(DeclaredBudgetExceeded): chi2 = [456231768135299957665/2305843009213693952, 1824927072541199830663/9223372036854775808] lies outside the declared acceptance budget  [assumptions=8, ontology=4]
  - supplied_camb_epoch_lower        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_camb_epoch_upper        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_eh_epoch_lower          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_eh_epoch_upper          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
