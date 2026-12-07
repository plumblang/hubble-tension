# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-370a1cd25d4fbb41768f733019f2955cb8f2c268fd103cc839b74c4241de5143`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `8fbdb6e4fd85118ee113a286e0505023e964ba068b39e09a67c0be2cf1c777e7`
- Inputs SHA-256: `e3a9352832dc749c27386dd66f8add3ec22611e99aa3b700dbddbaaffd4d7b6d`
- Body SHA-256: `827ea66d09744d33fb8e32862617ab835fd4f9cfd8b400439ef48bb5e3178367`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=2, candidate_assumptions=12, price=19
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.template_near_fiducial

## Open Goals

3 open: broken_premise=1  unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` |  | `regime.flat_lcdm_background` (regime_approximation) is not discharged: Spatially flat FLRW radiation + matter + cosmological-constant background. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 2 postulates, 4 calibration floor, 2 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
