# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-5e4f98086891ae3b18f9755eac8cb70083e67fa0c4bc9ba91cb3636dc77a8572`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `6034ed3c894d4e4eca39a3f7313c72c6e6005726beb6f5d32e54522cfb185b57`
- Inputs SHA-256: `22edbce42f006bfc849d4a2cbe044048b05ba7d840a8628d6df905f82205dc81`
- Body SHA-256: `54e16d2cdbf52427e773606b94bf8db565f089176d9827aef04ed6fa6bdaf64f`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=0, candidate_assumptions=1, price=20
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
