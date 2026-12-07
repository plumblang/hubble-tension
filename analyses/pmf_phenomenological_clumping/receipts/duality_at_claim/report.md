# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-b2f9567538f6b55d4ee7fed0c2aba21ebb8d2558e9d860f9c5aedcc65877cd7f`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `ce7f1b9b38687d82b5f7588f924ae3128b5f52d7cc627697c36e80785cd75313`
- Inputs SHA-256: `ff3db5829280f5ad3f81d597c6d0502078313ee32f4c6987f074ae92d8b3f043`
- Body SHA-256: `280eb778d7f0aae8109e93eaf2390f9069d91b17e6c7789b8a0f14a5c20c602a`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=11, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: ontology.cold_dark_matter
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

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
