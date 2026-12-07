# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-84563ee0716ac31fdd1b23685ca51b4758d91abc2b611ce6acea1782ff1cb2d8`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `3f1888bc561c3e7155ed6ae8402b5276244fc186f9d3404441fd2528c0f3685e`
- Inputs SHA-256: `f634b284447a1c1c4ff648a3554cb7891a2c04e432ed5bdcff31ceae6593ee3f`
- Body SHA-256: `46e727a9f4704d7022254ee63af8168f4e1d49951e321515acaa6ada2f8c5afa`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `ontology.cold_dark_matter` | supply a reviewed bridge granting `ontology.cold_dark_matter` for `desi_dr2_bao` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` |  | `regime.cand.chandrasekhar_luminosity` (regime_approximation) is not discharged: Standardized SN Ia luminosity scales as the Chandrasekhar mass, G_eff^(-3/2). |
| `unproved_assumption` | `regime.flat_lcdm_background` |  | `regime.flat_lcdm_background` (regime_approximation) is not discharged: Spatially flat FLRW radiation + matter + cosmological-constant background. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 2 postulates, 2 calibration floor, 3 burn-down targets, 3 tested domain

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
