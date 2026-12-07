# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-6860f3bd0190c4c6d99d7c47635ae171e48adbde554a44634ad1dbd0fda938ba`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `93f19a084f152a6667e06d7bf6338866f3bc8a9e8753df0e616991f01f9ff3c3`
- Inputs SHA-256: `15a69604b144cbac5fcb6064d413ef474dc502e69ce026ab4cc2355f6540b2a1`
- Body SHA-256: `e1304bf406a84116bbd0bb60654b710667053d7564cd0439f73c8e2393c3ceb7`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `fraction = 1`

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

- Assumptions: 0 discharged, 0 postulates, 5 calibration floor, 1 burn-down targets, 1 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=0]
