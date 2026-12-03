# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-af81898372ce7ee6887932b9fe49ea670e8c92f3a4357b9211c20f7fa720ce2f`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `5f8095a727df5d748cdca1600c2797bf3bfb2b703d7bd24baf3ee033ae9e60a5`
- Inputs SHA-256: `833f9a1d3898dac0a5728b0091a592f294f56d8e616033842fd2827b33af278d`
- Body SHA-256: `e2f3ff8f97e1c1ae0c40d584b44b3ae3f009ee6569233ad0bda0ffbbc1587f6d`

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

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `quartic_early_modified_gravity_at_claim` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=4, ontology=1]
