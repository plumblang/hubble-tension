# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-1ac7b8e0ebccde0567580b17456fa6763325c14ca29a79cac132edfe02baa987`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `a2f400c4daa842fd4045a9b8b5a6c7f09e52c03fb6156c05f87a5b3587ed3b21`
- Inputs SHA-256: `30a733e0dc75be61731705c00c44d7573896f8caefc04f92ebfa37a9e5a1c07b`
- Body SHA-256: `74f7c65fb71b217ac03792a1a6548eaf08773050d1c8c2e7caabc3435c3a6d29`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=1, numeric_literals=5, dropped_assumptions=0, candidate_assumptions=2, price=6
- Unused Parameters: M_B

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `late_g_transition_at_claim` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=5, ontology=1]
