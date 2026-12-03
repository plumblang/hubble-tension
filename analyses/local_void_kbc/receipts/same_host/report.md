# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-2fe5ab1bf7134863d95ff3a40c5936431bb8c16866bf3c8cc1621215b4885452`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `5e1371d57fe1f7ae1149a36fce68c3a142f795cbcb6b5d7d6a57a22e4d9a448e`
- Inputs SHA-256: `9cfb5c78d69ef8f75fb5b0274a274a60521a7964ac2ebea6ad66ef3be06e2a81`
- Body SHA-256: `cb4c4883f60c7b2709e3f44942db0458d3ffd74643c3889f924297fa5d61cdb6`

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

  - std.cosmology.same_host::paired_hosts BLOCKED(MissingBridge): no prediction maps theory `local_void_kbc` onto role `local_ladder.ceph_minus_trgb`, and no chain of at most 6 rules reaches it  [assumptions=4, ontology=1]
