# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-745fa79b5a8a860de0000c947d0ce04003475c4e537662efb66c2cace8b4da3f`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `02d97f114de35e9a8d367d1a436396f0a2a0ada96ef51d7700a9b506e6aac640`
- Inputs SHA-256: `67db1e03da58ad909ed58d334487f0f2c0d029687babec811dae482ccf0afc7d`
- Body SHA-256: `f0562d76bc6023d54e03f4fa514c30afca4a92c24b5d02057341cd253feec1e9`

## Audit Summary

- Status: `uncovered`
- Next Action: `provide_bridge`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=0, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `quartic_early_modified_gravity_at_claim` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=7, ontology=1]
