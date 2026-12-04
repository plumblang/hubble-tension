# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-954505d7672f7e5aa147fa70f1fc16b59fa0a188c73c665b08dedc86f9ec420c`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `9349f8733e31dd71924086e61da8b5e9fc83c09b444fd955c2367a446dc7dde2`
- Inputs SHA-256: `45904a98908eb480f834e0434add452cba677239122abf519877f19f8c39331a`
- Body SHA-256: `2364b4b5e0d264a162801b46e603ac3ce5167c4771a26e7135e2a63c72d994b4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=10, ontology=1]
