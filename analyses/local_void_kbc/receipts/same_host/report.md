# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-097618b96919639e117a216ebee3d6294056de38ff46a5eb1d2a0f6bc8906bd4`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `5e1371d57fe1f7ae1149a36fce68c3a142f795cbcb6b5d7d6a57a22e4d9a448e`
- Inputs SHA-256: `d8410e326bb31c9d82671220deb10fb45b304546dcd11f0e5e4300c8a56fcdb4`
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
