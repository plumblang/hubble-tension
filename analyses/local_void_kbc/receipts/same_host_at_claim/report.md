# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-54977d51f0a3ed39d04d664bb7c2d12726eed2fce8cb53cd0af73ffddd9bad85`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `26d397f0e2660faa7da798d7e1420614cbb11c11d97433aaef2b33adce8b2191`
- Inputs SHA-256: `5dd394f56c2f448eb249ebad00c9d79556dc8c5c3005d754c73f07f05738bdaf`
- Body SHA-256: `0bfbb91306e139da3b1eb490c3721c4b321e683c3e40f3752c2607fb8eb5ff15`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=1, price=8
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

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
| `tested_domain` | 3 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=10, ontology=1]
