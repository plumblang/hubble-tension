# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-43de043551d65c2190239cb0eb73bfec92d33a8aaf027e30e6035de96e2a0397`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `4a63c37d67995b26b8e0a7694cdefe589f769ac38d6a2515f45056ba706ffd72`
- Inputs SHA-256: `05db446c627980a556e6d5f921ad6c28ea42269de47d76cdbfbde9f9c285e6f5`
- Body SHA-256: `d68dc9055c412835cda783c5dcf5df135a99338be996686c021a0bf45543606d`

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
