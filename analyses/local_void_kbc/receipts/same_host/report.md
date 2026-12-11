# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-0470a76f834543adc8f993f2b4c52cd43085c15d29643fe2a028615e1b026519`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `edac056148e11707a8089ae524c28e8af3a20c98ec7424e5b39b65042d38de55`
- Inputs SHA-256: `7c3023900c1b22fe257f79b95b6049e285bbb032d5f788fca87cb2789883a33f`
- Body SHA-256: `5662703ced5165ff43d92b4f3a0bc658951a10c99b9885cf52e1541cace1ad75`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=2, candidate_assumptions=1, price=10
- Unused Parameters: external, radius, strength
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
