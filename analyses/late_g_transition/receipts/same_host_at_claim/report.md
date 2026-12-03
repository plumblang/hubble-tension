# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-f5841569bde1d0f74fb04b7b44b971603d3b862c823f2aba32d530cc9b860609`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `a2f400c4daa842fd4045a9b8b5a6c7f09e52c03fb6156c05f87a5b3587ed3b21`
- Inputs SHA-256: `31225040ff0c8f427d8f9d99847e9f77a9196f1a8c44d8ca43e44d2855927ccb`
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
