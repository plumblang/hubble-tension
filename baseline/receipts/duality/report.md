# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-32cc36856b13212ba4a09b678aed854ad0a7c43bafce5bae2162221c7a0ed873`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `bc9f6c57314759b5efc7aa65b917efd970c8c9c6d48b8242cf7a4aab52979d55`
- Inputs SHA-256: `6be0187d15b2fc70b6803375acbc4b8a33cf098b235d633961128c8038fc234b`
- Body SHA-256: `230bc968ac47a82caca2138187690f766c7ad049ced752b9055004b8c2c49501`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=6, price=2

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
