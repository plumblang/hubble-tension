# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-14c2409d878fa72469cf2eebc17021d3c78bfe75ca3a138668445bb14d50c372`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `df856b3c96a5a9c1967f54e9742e1924f72d0f3b130bba6bd14e92477906f3d7`
- Inputs SHA-256: `79f617f3df8ab1252f7af1d537a58cdfdcc977ec45187cbe01c9833f7685bd07`
- Body SHA-256: `42fc119e6d4a6b207cfc281477744ad7d6a12ba5132f008272ae97fec2e62ebf`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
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

- Assumptions: 0 discharged, 0 postulates, 5 calibration floor, 1 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=6, ontology=0]
