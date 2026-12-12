# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-e2d3fb83f02864a010b6c9877f2529f8301bf855fd32ca073014347e3a95da47`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `1f653a11d934f6dcdddc6dcd4aad98cef287c95a96dfaa8a54580234912bd962`
- Inputs SHA-256: `613a3b9329139fdf48ec21085784554eb30aafc85303c1f9df9a2eb6db5caf49`
- Body SHA-256: `1b1b395e353b9a75f0eb3c24fc0be80e36b21527bb4be47e11fef71f85cbef1d`

## Experiment `same_host_at_claim`

Theory `local_void_kbc`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc  fixed_point`
- fixed `external = 0.055`
- fixed `radius = 228.2 Mpc`
- fixed `strength = 0.0000376`
- unused `external, radius, strength`
- missing premises `calibration.n4258_only, regime.paired_stellar_reduction`
- premises `open=1`
- Results are conditional on the recorded premises and apply to this point only.
- Complexity free_parameters=3, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=1, price=10
- Study admission `within_limits`
  - std.cosmology.same_host  price <= 12  actual=10  met
  - std.cosmology.same_host  free_parameters <= 4  actual=3  met

## Open Goals

2 open: broken_premise=1  unproved_assumption=1

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.same_host::paired_hosts / cchp_r24_ceph_minus_trgb` | `calibration.n4258_only`, `regime.paired_stellar_reduction` | grant `calibration.n4258_only`, `regime.paired_stellar_reduction` through a reviewed prediction or rule for `cchp_r24_ceph_minus_trgb` |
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
| `open_premises` | 1 |
| `tested_domain` | 3 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=1]
