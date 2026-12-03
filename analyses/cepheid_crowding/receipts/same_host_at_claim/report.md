# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-603720673d152e5520dc7ba9ac9cb9bc8cf4ab055f8e30f3e76c90bf33a2839f`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `b7b6a66a81a0c27c11760af4ef3a936e3f409342e2405fbf158cb3e545a7e152`
- Inputs SHA-256: `5f3d1c360afda02f92c160273229252d7f38ef61e0696604dce4290c295e7895`
- Body SHA-256: `68830c5f1dfece31fb063c98ad8dee21932adf40f6520f752d7687937c16db89`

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
