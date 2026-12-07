# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-60d5026e4be27161d635eae68050393149467f6933c3b46bd063ac422522a849`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d859234cfd6ede4b5edceaf2c252951d8c0ecd2bd932cb210afb50c3ea09a3b2`
- Inputs SHA-256: `4e8ed9e6f70cda8e7987c032213f8e68204775ed6652f59e31dfbd9a663f43b5`
- Body SHA-256: `0cc032d9d4ebaa0d185b25e2b76d09667f44a72d7a06cb447444b8e9a0ad8eed`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.n4258_only

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | supply a reviewed bridge granting `calibration.n4258_only`, `regime.paired_stellar_reduction` for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.paired_stellar_reduction` |  | `regime.paired_stellar_reduction` (regime_approximation) is not discharged:  |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 1 postulates, 5 calibration floor, 1 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=1]
