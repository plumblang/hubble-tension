# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-73dee327f3f55858d875dd5c674f99b32ebb9b3eed217c2bc4ed306d1da8f5a7`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `c415e236401d2d9e89f4e34e56657a1c69564bd483695f48466f8708c356511a`
- Inputs SHA-256: `63b5db9621955f1506c0a7203de29d62cf231b675760aeed19d430402a7d320b`
- Body SHA-256: `dc42ffd6a2e4e4e2280c3db4fe699a7ac6d4e2bc94bff5c0688929db0fe6ef7b`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=4, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | supply a reviewed bridge granting `calibration.n4258_only`, `regime.paired_stellar_reduction` for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` |  | `regime.cand.chandrasekhar_luminosity` (regime_approximation) is not discharged: Standardized SN Ia luminosity scales as the Chandrasekhar mass, G_eff^(-3/2). |
| `unproved_assumption` | `regime.paired_stellar_reduction` |  | `regime.paired_stellar_reduction` (regime_approximation) is not discharged:  |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 1 postulates, 5 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=8, ontology=1]
