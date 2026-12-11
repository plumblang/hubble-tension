# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-d79e1ee56a639e9943829281ad3478027bc4e5fd9dc0b752bd66f1a3c8fc8371`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `13e77be874f1f95e3380a07bc48e4159b289b6b5f4ff0f838904cdc877dc1861`
- Inputs SHA-256: `abb99b2ebeb9c3b7f05b5ddd5f36f665fce2bab7829f566190c016d0527dad79`
- Body SHA-256: `9913db7abb65d0edd624d94f7b0dd2f0d03fb89a89f1dede9ed23f361441da07`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=12, dropped_assumptions=0, candidate_assumptions=2, price=19
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: calibration.n4258_only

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

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=1]
