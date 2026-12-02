# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-4b287e06726eadf80d3d54974a4d2770c1c7684c1c466d7ff724241b8868d59a`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `0f9b6ee270ab7509dd0f93c8576d6ac56c1dd86b9bc2ddce486b520acb31295b`
- Inputs SHA-256: `54de53ea68f490e7a8440251ecd264bb72738253f28a0413fbbe2593db2fa6e3`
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
