# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-24d981cf2150bc454381311599f705d2f0309023619ae274ac88435d2c10a400`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `489375684723fd24b771295ea9249db784ef858f905fdc6d2ed84404b047da9d`
- Inputs SHA-256: `0e2563e177f236a179dabc6393d1782da98b4f96e100da14bff0fc969eda10f3`
- Body SHA-256: `6bb41d33b112b41f92115e6ccd636b99fabdb9db0dbea237cd781fbbb7bedc8a`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=0, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
