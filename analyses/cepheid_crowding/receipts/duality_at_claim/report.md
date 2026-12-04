# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-7f8217374b1ecb772a714aab8d4519a6b694d88be1df5e07f82801b3f85743d0`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `9a7821bb37716ee784d3d0e7a967e4fa8e1aa2ae3fc5b208fa8fb93b71224020`
- Inputs SHA-256: `bd9e0664b7558cd8bcd7f14f6e73e1f85752d50e789835ac1ad6f80439f416cc`
- Body SHA-256: `3f923cb61a3c129f1b316a63a9859bfac589d7961cb8fb5c762752082e82667d`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
