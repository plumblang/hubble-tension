# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-2813dcd31d0aac902b838e12a20d4c4e9685ef6982de30365c2de5528c926081`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `82ebd38f6fb0415b842c0481be8c3a504fe3aa101b2f1ddc910b073c1c3b2b26`
- Inputs SHA-256: `69340737d94275365bb3ce567b6a1cd596b351f6a5ce6d596169ba38d7b90d07`
- Body SHA-256: `4bc22f3b0f8cdd44f746f91f3b479640fbeddc6fcf599fe4afc5df0b059ed2aa`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=6, price=29
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `F = 0.675`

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

- Assumptions: 0 discharged, 2 postulates, 2 calibration floor, 2 burn-down targets, 1 tested domain

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=7, ontology=2]
