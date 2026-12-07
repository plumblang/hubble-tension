# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-c15d57e94e52736e19db6657d7a9d0f50fc7ba309d501118c3aa17d4ad7bb4f3`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `fb8b6d372abbfbdddbe58b0ed33af842db6ddc8838679c0d11596226f06a18c0`
- Inputs SHA-256: `e99bc8b7f4f4fee718b7aae09a205277904be14e6fcc0146c0078855416afee5`
- Body SHA-256: `b2267473bb607e9465fb8e2fa0aad891f4615767db6272833f89d4b49975b4fd`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=0, candidate_assumptions=16, price=29
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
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
