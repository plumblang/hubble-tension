# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-6951c9f91a9fe3be980ad9440e3b4de22b91c2e4bd029f29f5aaac12cbcb5d86`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `c2c4e839c318400bf7f6059e850212266bc6aac66e66d490484151e2a635dd67`
- Inputs SHA-256: `d43f7ce2b620cbfdee7f25c0f34e7574b42bb3ed2d777a21bcb9b62d948ae2cd`
- Body SHA-256: `fa7e688a5aba44c321258e2e8e779e119e062dfb45b67a90cfa1f3e6150dd516`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=5

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `cepheid_crowding` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=3, ontology=0]
