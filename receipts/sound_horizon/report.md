# Plumb Receipt: `ladder/sound_horizon.plumb`

- Attempt: `attempt-1794582e0370`
- Target: `ladder/sound_horizon.plumb`
- IR SHA-256: `1794582e037013fde6c7a2e988a70b63b4c633043109f7478130c6cedc55ce71`
- Inputs SHA-256: `c00d9e2466d225c27cd5b3dd0e4b1c1d9c2729644676d2559a931ac2233d0ce1`
- Body SHA-256: `ffc9579d016983efed3d64cbdb8598d98fbd6eae5a67e48dd400869553f8196d`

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
  - eh_epoch_in_camb_convention      CONFLICT(DeclaredBudgetExceeded): chi2 = [456231768135299957665/2305843009213693952, 1824927072541199830663/9223372036854775808] lies outside the declared acceptance budget  [assumptions=6, ontology=3]
  - supplied_camb_epoch_lower        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_camb_epoch_upper        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_eh_epoch_lower          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
  - supplied_eh_epoch_upper          CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=1, ontology=0]
