# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-567d1ed766285dc56c5ebbbbca8ad46cfaa378d7803ccb690b148dc6796e36e0`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `ea0fe01ef15c5dcff365a451054179d34e076d9264b5bfdf1864aab854735359`
- Inputs SHA-256: `a09200625e31e158e2e464a6beed8189245133997fe8078872ea2e81b9e2b411`
- Body SHA-256: `3e0a797bfdcfef5b6d94468becee65fcf5811d45db0187644bee533e7d4f4495`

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

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=7, ontology=2]
