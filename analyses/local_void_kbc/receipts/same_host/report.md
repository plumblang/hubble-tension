# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-e3e2068a5a6f7f4c5bebddf2e4320f2308c3d94100124599be14d5b8f7ea4ca8`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `4e6a81ba0be295ad107623d15bdf7bc592d99e57cb8f74e023c36a6eb856d235`
- Inputs SHA-256: `e3101537d6f6031d2600bbd4e3c87e3a80aa549a506a9be1f1e5b23f92d507c0`
- Body SHA-256: `f0fe514fb8162fd4e23496af01d1ce040893b248a2b3c18c125fe4ca9da3fb50`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.n4258_only

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=7, ontology=1]
