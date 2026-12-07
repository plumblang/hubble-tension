# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-ba01b0e9297e9f747f689b247ba44e909f91a94f8368e1398a3651878ec141fc`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `472e5ae6df916cca7e3733ebe502656f1e6f149221234e1256c79efb0da088e8`
- Inputs SHA-256: `737be7cafb275739ef51ef34cbd639b75970c6845f52e8caa494038b904f9616`
- Body SHA-256: `95b26da8ad1d6cfe7c5b9853a84118fd29bd1b10caed89c5389de5a9c1279142`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7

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

- Assumptions: 0 discharged, 2 postulates, 2 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=2]
