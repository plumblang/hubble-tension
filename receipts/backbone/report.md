# Plumb Receipt: `ladder/backbone.plumb`

- Attempt: `attempt-b6599d07f1b689f5b5842eecb49d90b1ed2779aa87bfb31494d60dfd8a73b6b2`
- Target: `ladder/backbone.plumb`
- IR SHA-256: `96e919de1e3a690be6a4f7e2fdf9e964f84f8371d417329fe766afd0e6402d66`
- Inputs SHA-256: `6dbb65a255d58340668c6e1d87aae93e2a687ce19b646ba933ab0a24aabb1544`
- Body SHA-256: `fdfcd08d7b3d637806f8f10deb256902b8b3a9fab64761711f7043b3691623f5`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 1 |
| `conditional_result` | 5 |
| `conflict` | 1 |

## Findings

  - backbone_lcdm_with_shoes_at_point CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=37, ontology=2]
  - backbone_lcdm_without_shoes      COMPARED(chi2=[1136263840007891832999/18446744073709551616, 145483279702615021445/2305843009213693952] (~[61.596986, 63.093315]))  [assumptions=29, ontology=2]
  - gl8_flat_age_matches_quad        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - gl8_flat_chi_matches_quad        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - gl8_growth_d_matches_quad        CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - theta_response_matches_fiducial  CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
  - theta_response_matches_high_h    CONDITIONAL(ReviewedAnalytic): the validated enclosures meet the declared comparison  [assumptions=0, ontology=0]
