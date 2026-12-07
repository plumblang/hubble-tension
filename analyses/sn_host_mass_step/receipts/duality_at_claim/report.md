# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-0a5a9ba3f08b977d153e227efe0acab96502c103813486ea8f761f7f3203ef81`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `cc58e6333c7364def87e9bcd40c00432cd5e98da96543a16dd78188c46ddb045`
- Inputs SHA-256: `d0c78a8f6f6e22d0c93a06a6929244db98fa3098286d0c4d9d1c0b808861d8a1`
- Body SHA-256: `fbe8a242916d76e2d13cf544c50dbb22774ca4a97d9bff7a89a2ccfc2a3aa544`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=9, price=3
- Fixed Parameters: `little_h = 0.73264`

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

- Assumptions: 0 discharged, 1 postulates, 3 calibration floor, 2 burn-down targets, 1 tested domain

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=7, ontology=1]
