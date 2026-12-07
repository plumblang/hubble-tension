# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-05603b1f3d1b1fecd783a8e14ca7ddcbb8fc8fc0c48bfe6f0517f1667a2ae950`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `321aed65445bc351edcf5a80d445461eefa00f0a2933f52eb2ac6d950f8152e7`
- Inputs SHA-256: `8ffb647a0fba350abee46262f3ced75c16440fafc12fe28eb5dd0bd4c9a8f238`
- Body SHA-256: `88494d7d74ca8300794cfaedc34e69f40ecfd783229a5487e98e1b90768abc8b`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=2, candidate_assumptions=13, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter` | supply a reviewed bridge granting `ontology.cold_dark_matter` for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` |  | `regime.flat_lcdm_background` (regime_approximation) is not discharged: Spatially flat FLRW radiation + matter + cosmological-constant background. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 2 postulates, 2 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
