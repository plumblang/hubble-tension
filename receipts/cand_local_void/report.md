# Plumb Receipt: `ladder/candidates/cand_local_void.plumb`

- Attempt: `attempt-f7f548209ef5c08c43bcd4fe76515ff70d853a819cf8b84eb6640c62e95613b0`
- Target: `ladder/candidates/cand_local_void.plumb`
- IR SHA-256: `51e040f265fae1326e90a544b0be3b89d1112071ea37ba924c1c2277e46457f3`
- Inputs SHA-256: `5c512f72e0e46f76cd3fc013e9ffb0aac018d08ff1ad0bbbd34da0d882a2bd06`
- Body SHA-256: `8323cdc0d81bfad41b1693aa89c2d000e61255932b064cdf160d5a3ce465bd62`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=1, price=0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 1 |
| `unassessed` | 1 |

## Findings

  - hubble.t0_core_audit::core       BLOCKED(IncompatibleConditioning): `shoes_2022_h0` is conditioned on `shoes_cepheid_sn_ladder` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=14, ontology=4]
  - native_r22                       UNASSESSED(NoCatalogueEntry): Native 3492 by 47 GLS fit and projection certificate  [assumptions=0, ontology=0]
