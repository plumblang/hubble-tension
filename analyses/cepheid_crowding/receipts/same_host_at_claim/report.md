# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-7d3df2c4b10beae5d57b9827315ec0523afc13f64f19ac528af798c3da8f206e`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `48157973e6e26ac16e4612cdc8ea2b76b105fc5716812727118798baad43bdb0`
- Inputs SHA-256: `0e3b047a7c1f687f8810ee16000ca9a90d40b8ef8a5630248ecb389659a5a192`
- Body SHA-256: `7b159522d9257cd4b064ff3ffba78d8e8fcdc2b789488acc1387d1fa7fb24445`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=0]
