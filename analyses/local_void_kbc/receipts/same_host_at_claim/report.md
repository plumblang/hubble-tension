# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-ecd5ea54e94f0eb10b99ec3277766ad93e77305765bc2fb80946d82fed88aa18`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `6a2263b1ed796f13ea721f0c5826ece29d9c82ea17469816f279d9f4528da0f4`
- Inputs SHA-256: `f4ccf3c2e49d4e503dc85c46a3740dcfd4ce9998da32e12abbc091fc58997cb6`
- Body SHA-256: `9b940d6c63c6f469e16b678034daef61236551ef896a08b63140bbd591b290cb`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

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

- Assumptions: 0 discharged, 1 postulates, 5 calibration floor, 1 burn-down targets, 3 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=10, ontology=1]
