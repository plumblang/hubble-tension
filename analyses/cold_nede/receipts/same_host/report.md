# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-a8981897b7e1ec27199f5d16da38d35ed13aa1b79479a0e147fd0d4b50bd1b0b`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `a6b0a417b69d217ac15eb56831cd8fe05e88003c95e3b2cd2f8030d217b2363c`
- Inputs SHA-256: `b0e5048cc65f34ec1be069cc9c2b387471d4994770c1e92e4fc4dace82cf3e03`
- Body SHA-256: `35bc02c0ed2cc7c51d0f4f7e1ec14486d9daaa1c9c1f2b5dfa5dd79c1c4220e9`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=0, candidate_assumptions=1, price=17
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
