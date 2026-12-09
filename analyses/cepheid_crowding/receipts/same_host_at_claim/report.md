# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-665ee6542702d04a43608a0ae3a6a58c08da85431075df4551ac9ef80e461d37`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `c4c1251bf8e6777b863695441403ce81813d985ebf610c438213fe1011ae465b`
- Inputs SHA-256: `cd9ddfa2959a8af3158495ed424f3daaeaeb4c19b840a09910b76492c8e82b8b`
- Body SHA-256: `706d8ba72d06cabd2cc663a0c2bbdf4601ddac4eed810898ee27eb4bf77e9ff1`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `fraction = 1`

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
| `postulates` | 0 |
| `empirical_floor` | 5 |
| `open_premises` | 1 |
| `tested_domain` | 1 |

Open premises: `regime.paired_stellar_reduction`

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=0]
