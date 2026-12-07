# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-37b33f42374df6f7a917201f127971e79538362b44b031428b0c267e2ea43d38`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `7d88aed1b5ae2c78bcda3d522b5b1ec81c7ba66581fe4d58104841fdd1486ca6`
- Inputs SHA-256: `d35f1b66dad7c3f61c76964d809e9a2226514b090ca6a85acc0b627fd11952d9`
- Body SHA-256: `d2c77fa32f5f71d276d8a499bbdc523eb8be9d279123f17b9998242caba1e88e`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=2, candidate_assumptions=13, price=12
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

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

- Assumptions: 0 discharged, 2 postulates, 2 calibration floor, 2 burn-down targets, 4 tested domain

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=10, ontology=2]
