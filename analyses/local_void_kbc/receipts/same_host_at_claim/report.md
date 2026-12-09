# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-81dbc1442400e7031fb84a2d7a9e084018b64eee180af3ca79b844ff0557a9e1`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `c432cb4eccede42ffe3cce3036c71ffac9e983916cab20404616a3cec7032655`
- Inputs SHA-256: `fecca3fb2c564399bedb0d32cee8e0eea2ce30c7e5e4c89fbe53d9b06c9a0143`
- Body SHA-256: `c9cf468270177a1d938817f5a065c0f36200fd4752281b89401331dbe63526b4`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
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
