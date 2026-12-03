# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-4a39966af79661dd4b5312af789ea300e33390251c28dd3fcc0c2b4b529a6368`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `e65e8c600b085d5a0ccb0fe40240cd3965e936342cf370f3d1993351bbfee5ae`
- Inputs SHA-256: `979526c6bce02d9230a74215428dc6f5d55ea9e4fd907abb8af2f98bb07d2f8d`
- Body SHA-256: `30040fe4df42190242dad37c083b25fc5949a678ffd1082187d673cf69a1a280`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=0, candidate_assumptions=1, price=9

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `local_void_kbc_at_claim` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=4, ontology=1]
