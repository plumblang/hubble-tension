# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-976569e5779542aff2a195a5cef56bb9170fbc58885a84a1f7cf4cbebd28e239`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `040fbea339d64fa42928a0b24578931f445e16e2294ecc7c9f112af4bb66de1a`
- Inputs SHA-256: `71620b8d870534d59994b1712a446c421d9907196f592fbfee65df2e8da4089e`
- Body SHA-256: `506fdb1e5979fc949a4931928fecc889ca1fc49dfb83bf4a51148817b61cb85f`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5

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

- Assumptions: 0 discharged, 1 postulates, 2 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=5, ontology=1]
