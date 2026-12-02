# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-7022ca523d92e71a61babbea60ed15959eb0404c2bbbd09ee83dbc906cdd7e9f`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `7482d11a45ce0d9c8a2a6b6828d39a0b78f13c4eab3ef140955cc3b3a1c57603`
- Inputs SHA-256: `bc30c5c82566c5dbba3ef5d500bd28a633b9b58994500202c7e3ac6e8c6c1377`
- Body SHA-256: `3c417fc70a866c3f0552c234f319d409cef3f417ffddcf19662731aa86dfe5d2`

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

  - std.cosmology.hubble_companion_same_host::paired_hosts COMPARED(chi2=2565570031457820002108634191372193866/507058725992252991607672324038102065 dimensionless (~5.05971))  [assumptions=4, ontology=1]
