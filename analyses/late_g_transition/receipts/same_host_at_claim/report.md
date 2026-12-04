# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-efc456ede713877a2a6c590e9437ffdd474a7a1f8671fb5c4f6b9e3001fd8f6e`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `f5cbc6e54dc094a0b355f0d572bda53ff8b7e8b4dda56cebfb01cf1054eea749`
- Inputs SHA-256: `c018f86e921fddff561b8cd59757a190b9f5b660fb8e8f5e7b91c74fa5ba7199`
- Body SHA-256: `dc328366bdda29276bbd71c0617313bc23b295d9ba949da479eb7bb114443424`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=2, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `late_g_transition` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=11, ontology=1]
