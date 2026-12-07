# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-fba9db3bcc3453a56fdae9e20315a8528745c3703d9b1d0a5e84269770adcc0c`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `6cf3cfdb2e6b3c716430d701e1fe0da5f0c900fefd9a0d6abd95101a6bf62788`
- Inputs SHA-256: `d282f6f6570b69b79a1ef385dfcba2f35defd010a9a716116777b4c0bd038d5b`
- Body SHA-256: `34fc3f02ba451a43f14d61774b07cecdf55b24444a3863c960b99a0a78046837`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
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
