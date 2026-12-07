# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-54d1cad244c1a5b9fc229ccf0def12f70161f65a97e3b61233165112c0561979`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `726ddd9aaca57cf39c45d51f210050132e488788eac5aee72f6c57368f29d634`
- Inputs SHA-256: `499985acde8c763e1b0d573a5c46a4107774578f61ea15caa57f8706707ba454`
- Body SHA-256: `284185609aefd88e752896d45eba3d6a683063823533a0ba5cc00c68852d1614`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=1, candidate_assumptions=12, price=14
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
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
