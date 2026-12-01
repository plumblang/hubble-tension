# Plumb Receipt: `ladder/same_host_differential.plumb`

- Attempt: `attempt-d4dccbd705667cd58c69e7cf89664713446e65271072ed8cbb75855b96a6d9e3`
- Target: `ladder/same_host_differential.plumb`
- IR SHA-256: `6d6cf0c83ec47c7b32eb75231e748e5716c1be25e5da70e6f918cac4552e6b0b`
- Inputs SHA-256: `bd8f212dced4e578839a19bc663a4c92b8a545b9a24baf33d1e97eb82c5bf740`
- Body SHA-256: `4d40a31c978dbe7b83b2e87eccce2ce19a237332748e75ccb0c7f74ffa2a5582`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 10 |
| `blocked` | 2 |
| `compared` | 7 |
| `conflict` | 1 |

## Findings

  - converged_hosts                  COMPARED(chi2=78121582840820076650730923/18370214548257767103778155 (~4.252622))  [assumptions=3, ontology=0]
  - geometry_sensitivity             COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 (~5.05971))  [assumptions=3, ontology=0]
  - jagb_weighted_mean               COMPARED(chi2=385876490453857258016/137473220552862765435 dimensionless (~2.806921))  [assumptions=4, ontology=0]
  - jagb_zero_offset                 COMPARED(chi2=1630013215134873859612/579938480908218800825 (~2.810666))  [assumptions=3, ontology=0]
  - large_offset_at_90_percent       CONFLICT(DeclaredBudgetExceeded): chi2 = 26465315720531239899586089301081529998/1521176177976758974823016972114306195 lies outside the declared acceptance budget  [assumptions=4, ontology=0]
  - large_offset_at_scope_budget     COMPARED(chi2=26465315720531239899586089301081529998/1521176177976758974823016972114306195 (~17.397929))  [assumptions=3, ontology=0]
  - overlapping_reductions           BLOCKED(UnknownDatasetDependence): `matched_delta` and `jagb_minus_trgb` both read the shared lineage origin `f25_trgb_overlap`, so the joint comparison would count it twice  [assumptions=4, ontology=0]
  - paired_weighted_mean             COMPARED(chi2=6216000357491192099666905490232106454615366341452874513357476050049979057/1347993308191870544186239377158112876488952918847408982753950462514298880 dimensionless (~4.611299))  [assumptions=4, ontology=0]
  - unmatched_reduction              BLOCKED(IncompatibleConditioning): `matched_delta` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=3, ontology=0]
  - zero_offset                      COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 (~5.05971))  [assumptions=3, ontology=0]
