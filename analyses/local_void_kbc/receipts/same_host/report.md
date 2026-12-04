# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-c148517aef35475f22eab9a4771cf52e62ea99280bc286134d512837cc1ef9fe`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `8521cda4c29750ba8fbb7765dbb970f35b772a091636a0ce4866c3188b67d084`
- Inputs SHA-256: `7549dfd57911b4925faf349c9bc10ab18ea14e94eeca0b5474b3ca8f7fe78401`
- Body SHA-256: `36bacbdddb63fd1ba69f23b67b0706a4642f7eb5e4147e8b62f3976c468c8c7f`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=1, price=9
- Unused Parameters: external, radius, strength

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `local_void_kbc` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=7, ontology=1]
