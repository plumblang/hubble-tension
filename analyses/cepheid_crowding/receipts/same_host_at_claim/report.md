# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-9b0f2cdcc5f2c595f8ad53978c78b6d188ef011f5c8e5765fe14a1fe02ab0240`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `d6ba7627363f773bf89a7da3f9e4d12c324f54e1c6028e74915dde80a2c4a10e`
- Inputs SHA-256: `1fed954d7b30d6a39c68acd3856a54c4689dc34fe4cc841762c3702cab471622`
- Body SHA-256: `e112f0f2a2ae7b4d0a8b142833cc3dd8a26d58e9aa04d040822faf3e955c0dee`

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
