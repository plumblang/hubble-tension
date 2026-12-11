# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-a6ea65aaf21ddfa7061876450bbe5c571674a016c3c8814a435c4cec7cf51dd8`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `e320c3955aa6d2bf1d8287d7bac2bb38717ed65ac651ee28a4c78dd22c77b2ff`
- Inputs SHA-256: `4762b4890ed43deeac57c893ef2d7e4a67dadb5881edc3f826fed1e6bef366b4`
- Body SHA-256: `117f8e165613e03d98333bbceb6b80f7f8fda7797b472cb300ac7858434a4307`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=1, price=10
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
