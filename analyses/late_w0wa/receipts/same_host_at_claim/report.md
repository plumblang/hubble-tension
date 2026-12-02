# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-61d05d11ffdf530c2a0ce8da3c3c3569e25338d39c7172d03640da14ea059c4d`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `a860b3a8273f31aa5668ef555bcfe4d7e86d0d695193ab1be67b8aa8aab414eb`
- Inputs SHA-256: `063b4e458d22ddae632a5b03dc3317ecf9657937e1ef8e84cc6f38456be21759`
- Body SHA-256: `5e186dfcff19858bf92da756ef05a3f1086dbcfd9c59fddbbf88340f76efeadb`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=4, price=19
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=7, ontology=2]
