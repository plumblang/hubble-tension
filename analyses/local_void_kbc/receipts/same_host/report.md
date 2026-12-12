# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-afcd95e23a752a13247dd0e54dfa9b23617dd71b8f89b460c9e79d5553319293`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `506624330f40b71e0e7d21a85492f493a8394dc2f3555d1f6183297b4d5fdc33`
- Inputs SHA-256: `e9d751fb27655bf7cd3982e56bc7bf90903a89da7502f2a3bfef85cb323cd752`
- Body SHA-256: `db0513bdc0ec00f6c57eb548bb59bd0407ffc41c55a1a45c908c2aa9673908e8`

## Experiment `same_host`

Theory `local_void_kbc`.
Unfixed coordinates `external`, `radius`, `strength`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc  declared_domain`
- unprobed `radius, strength, external`
- unused `external, radius, strength`
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=1`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=1, price=10
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=10  met
  - std.cosmology.same_host  free_parameters <= 4  actual=3  met

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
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
| `open_premises` | 1 |
| `tested_domain` | 0 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
