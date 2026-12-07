# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-8a89f2446b8db046b14e44d6f7fa07b0a88a2e350cb44f1868641b90bc3591e8`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `2018e3dff897552b02f2290c44b5233fda8dda3444621694966eb704b667e401`
- Inputs SHA-256: `f28d9828ec66d0ffb4378b7dacef3ac8badbc755a4a1cf534879bb969bf9a767`
- Body SHA-256: `e791c434a67f367210e8c670da3cdc3323cd0c555b7d4c229e2e8d1aa2f48cb3`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=9, price=3

## Open Goals

2 open: unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `regime.flat_lcdm_background` |  | `regime.flat_lcdm_background` (regime_approximation) is not discharged: Spatially flat FLRW radiation + matter + cosmological-constant background. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `compared` | 1 |

- Assumptions: 0 discharged, 1 postulates, 3 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
