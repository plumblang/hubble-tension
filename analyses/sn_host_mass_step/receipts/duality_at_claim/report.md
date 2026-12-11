# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-5daaaaf15083f2bb29e707740559de2b5cfa2d54ef796576055b0065c79875e8`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `92425242ab8064b695cdfcca76b4178131e0bf023cf05ae1ce94a248b0aa002a`
- Inputs SHA-256: `b1b58378dcfeda9d2ea123986c5e61878f9636133abc295e1a95850ae4a2c708`
- Body SHA-256: `fc8be3d354487689431235929a0e07dd77690cf07c24912c154f622f79158177`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=9, price=2
- Fixed Parameters: `little_h = 0.73264`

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
| `empirical_floor` | 3 |
| `open_premises` | 2 |
| `tested_domain` | 1 |

Open premises: `regime.flat_lcdm_background`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=7, ontology=1]
