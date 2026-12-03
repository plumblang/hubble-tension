# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-78f0feca6f643a9f7300b19c1617c3e5ebe132fe6ab545a9728f9ec8b93558e5`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `e65e8c600b085d5a0ccb0fe40240cd3965e936342cf370f3d1993351bbfee5ae`
- Inputs SHA-256: `571199e029dab79c194b19b777ce9afac8898f960c91ccdd38b4cd44a2ac6be2`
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
