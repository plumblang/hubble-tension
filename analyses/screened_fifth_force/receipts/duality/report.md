# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-4f866a9d8a0ea36b8c5d699424a716c80ae9c8156948f291507e7b6432b814d8`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `42700fd371aa50e0836bed76bb3ee484abbc2a069088d49f1795da8b53583333`
- Inputs SHA-256: `f53c5db2251e45f4b1fb91e232cba65f948c0f21afc5c2c1aea048a7563c1174`
- Body SHA-256: `c5b85617c1df40e739148191efb130a5a3315019d9b27e4aa3752f040a4807e8`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=6, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=4, price=12
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h, x

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=5, ontology=2]
