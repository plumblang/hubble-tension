# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-e9055d5bedb63a8f3b3c4db299e7569f02b9df32fbe08739e57e7b05792d5b8e`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `a522c78e91e8be7f0148982a85230bf0d278fd1cc160311fbfb2badac24bb2ca`
- Inputs SHA-256: `b56ded66beb45180ac3b85e5e59333525d98fa18e53031e1362d77292d0a5b3e`
- Body SHA-256: `e9a74564318d97dfffa99caeaad9a140fe7f412a4c2372367d2266b53fb60677`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=6, price=3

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
