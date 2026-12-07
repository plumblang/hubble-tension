# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-97eac66451f17745f444974cd5d1a5fb66faced0c0cdae395adfd598146c9054`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `10d62edc0cf27398475e4e5f8d6598605279eeab1dd7b8e4216ef93d964e99b8`
- Inputs SHA-256: `745c49a179f2384e5b9420adb469f85a7ddb1233206bcd772b9bbfa9f71f40eb`
- Body SHA-256: `24e9c928428dea0971446a1f5b3cbcde911ff66a4e5419d2a21c65d0cbfc9793`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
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
