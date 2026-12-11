# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-644f31428b811e6b944967fc9797d8a1cb5cd48d9dd38555a0fd86801db5983a`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `0f838727ea5b931de115bf71562b8b706639b4b3f8cc2f1dfc15fe21f7ffa350`
- Inputs SHA-256: `36dfdac81111eee17db707a6363b446ff080fe262a07769b7da5b18538654b4b`
- Body SHA-256: `45696e3bd8e1b4cf8026a16f8630decd97d2453f55f438d692c73df6cc27714c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=2, candidate_assumptions=4, price=8
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 5 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=8, ontology=1]
