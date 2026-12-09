# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-e35e36697077967699e86dbf97e3a3975f4e7b0c843134e72c77995d985994d5`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `79f44a9fd05bc78658417913e4b11f1d1a3d83d7d2b361fea70d4a737d32e265`
- Inputs SHA-256: `f0f9ce50ad9ee42c37a3c87c03c99d744fc9897c07767ff54f9ed77ae79012a0`
- Body SHA-256: `17ce6c439e67da0d2475c9d59cac45294d15288eb3ce98d647081eee9568374f`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=6, price=3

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
