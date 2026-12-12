# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-b1cf3c5576437ee6c080d7d14893cead383756651f4345436abe8485a7da8af8`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `9f68ee229d3f9f6db62c60462f4f7d4a95bc62c76bb949bc71400c8eae3b14dd`
- Inputs SHA-256: `f3e2295060ac6ecec90b3e0de0d4f06c995876518f683bf1d363b30a25961716`
- Body SHA-256: `d445632b9c02cebb8a555f9fb8319dc2b588bcee63f74e2edcac4636e3325c77`

## Experiment `same_host_at_claim`

Theory `late_g_transition`.
Unfixed coordinates `M_B`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  fixed_slice`
- fixed `little_h = 0.6736`
- fixed `om = 0.3153`
- fixed `prior_g = 0.88`
- unprobed `M_B`
- unused `M_B, little_h, om, prior_g`
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=2`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=2, candidate_assumptions=4, price=8
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=8  met
  - std.cosmology.same_host  free_parameters <= 4  actual=4  met

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `regime` | — |
| `unproved_assumption` | `regime.paired_stellar_reduction` | `regime` | — |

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

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=1]
