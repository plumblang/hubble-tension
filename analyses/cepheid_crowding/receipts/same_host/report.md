# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-a1157b257343b23363c7c12df1921e913d8dc71d4ec436007fb1e38e30b9f07c`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `c16af9ab119fec9b794eeef5989cec4ae4618da857e2406c4c72aeb0bc5c1a84`
- Inputs SHA-256: `b6512a3b7a53551f1402c5c8d15fa936601e1bda767092d8cc90ab9d47086bc9`
- Body SHA-256: `f11aaa472a55d6b964ce4cc675c2b5ca24512e4dc1039f8abdd2e932dba3c845`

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

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `cepheid_crowding` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=6, ontology=0]
