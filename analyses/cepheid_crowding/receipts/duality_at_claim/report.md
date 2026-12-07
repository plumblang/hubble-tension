# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-09a2cb3535c56b22e62641255a66d203e86368227b52358f9d8f9e1ffb17adbc`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `5b3eaa01c5e295ecb73c88d59de624168d5c378d04214684e0349f8b44a6d92f`
- Inputs SHA-256: `a03a6a141feb279ba0ad9453fd441ce62b5e018680fe21d20374f15280cfa036`
- Body SHA-256: `016a021aff046c9bcdf959f7a03341610b396f57f91fd1bb26828ebe1c7e2fbf`

## Audit Summary

- Status: `consistent`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=5, price=5
- Fixed Parameters: `fraction = 1`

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

- Assumptions: 0 discharged, 1 postulates, 2 calibration floor, 2 burn-down targets, 1 tested domain

## Findings

  - std.cosmology.duality::duality_tilt COMPARED(chi2=841/225 dimensionless)  [assumptions=6, ontology=1]
