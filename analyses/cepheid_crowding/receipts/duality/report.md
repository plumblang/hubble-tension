# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-e2cbc8d239f419efbcf59cd2f53099670d7ec9ff1481ef9458ca98b4dce6fe87`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `f3b9a45a68c03679b22e6c04240f3fb765c0c7e06a9c1dbc55690b667917cd9c`
- Inputs SHA-256: `11a7d7597cef6e8e307f5f1bb6270af75cb117ca13dc63562e51e0c013da4d9e`
- Body SHA-256: `2a2679a8e54509022177f327c04575083c6d42ac054950d64a08f57d1ccb2235`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.flat_lcdm_background` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=5, ontology=1]
