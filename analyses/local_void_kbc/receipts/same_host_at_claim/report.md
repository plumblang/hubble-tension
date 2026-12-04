# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-a3876a95c5ea5fd26d89836df5e08a743413f90c8d1a4c2d6bd64130578cd226`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `3042f41a50e54e207a1cfb09a783f7306dd303e0d886b15f45ef6673ff11dd78`
- Inputs SHA-256: `2b1c5b6236434f880e8aa42d427ed23f71818fe067f57e21ee1b009fe476ae6c`
- Body SHA-256: `a58f3a2dc577efcd0c9daac9d9c1fdc02864bff80c64014b21bc597d0a122df4`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `local_void_kbc` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=10, ontology=1]
