# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-6a690c464ce16694a9a0f6ee133bd9717f21049b6941174ebde4427214a4ea13`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `1af40aaffc7ef5ce91267e125f3c5980f8a71eef7d5027e92ddc95ecc775cde5`
- Inputs SHA-256: `e415265a4d985090c20abe263ada9735c39cb4f7dc00670484947c5e7785769f`
- Body SHA-256: `d84aba10230044517e00c30c3b7cf9482c6d552905d2cac97b6d347347591641`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=4

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `cepheid_crowding_at_claim` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=3, ontology=0]
