# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-7990c28a8c95777033e8c6cbb378435124b2ca7392b501a888dcf8ee698f1166`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `9f68ee229d3f9f6db62c60462f4f7d4a95bc62c76bb949bc71400c8eae3b14dd`
- Inputs SHA-256: `bbb10dee6451b50c413cf655a5b1115357bfbc3eb5a2dcb5dfa56a7b2a6663fe`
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

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=1]
