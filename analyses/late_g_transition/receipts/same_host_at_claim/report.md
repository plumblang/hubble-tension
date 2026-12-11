# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-e4a0381cdf7d755197df5ed10d0c7a7750862d49d0887efc0d529ece8441a670`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `275255454356a5e7266c8bb1a59b59ff23758205f638b2941ce82d60f51ba955`
- Inputs SHA-256: `a4f2e3d996c34466d9efcefe7ad16d1a4f79ba29f1076bd60e7a16b64c8cb0a2`
- Body SHA-256: `fdfba602d3d2ceed1ff3d015dde4f8c1ba2d4ef652ec1f6dcab2b849bea5b620`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=2, candidate_assumptions=4, price=8
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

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
| `tested_domain` | 3 |

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=11, ontology=1]
