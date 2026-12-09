# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-99f6d5c9ee6261e84d9ca74bec984b59cfc500f15310813bab687a60c4cd9a5d`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `f5105ca0522af0d9a294d1d5ed2f94bd0499fc302e69d52f6f3358b5432cb5c3`
- Inputs SHA-256: `d85f44df96b08b965c4c9e6e261110bf0c9a98e56c35edd90281d1a07f0c6416`
- Body SHA-256: `38e806a32d2ac5f31d43d64a1e894c2366ad25c11208fb48df691fce38484a13`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7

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
| `postulates` | 2 |
| `empirical_floor` | 2 |
| `open_premises` | 2 |
| `tested_domain` | 0 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=2]
