# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-2e4cdcf676790f8b0955f8b203bd47bd125416062e24db616e9483c332d06387`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `cfe0269b16e68a75590916fc04cb8633552ae01798c822c05ff645c884f7d221`
- Inputs SHA-256: `9bd73da3490c0d2db698283570da2b6b20e1f9b293bd917e2ca861ccbab2b8a9`
- Body SHA-256: `c1502b6d2bd6f0b1b2b77418773c78079a58c321234c40e4ad1ccd641320950b`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=4, price=6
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
