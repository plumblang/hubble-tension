# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-955aa51f616ee06ac46ab17164ffaf0d56a1930ae92c115f7ea03af0d459e33e`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `0f9b6ee270ab7509dd0f93c8576d6ac56c1dd86b9bc2ddce486b520acb31295b`
- Inputs SHA-256: `41651d942fa46a80a08370c4e29ab9e9e9008f3f321c369ca2db5c01d4e87e01`
- Body SHA-256: `cc7d464b3da9afe48f935996771c71a00689e980c8e0b4bde12e88cf23205438`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=5, numeric_literals=0, dropped_assumptions=0, candidate_assumptions=3, price=5
- Limits Exceeded: limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Findings

  - std.cosmology.hubble_companion_duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=4, ontology=1]
