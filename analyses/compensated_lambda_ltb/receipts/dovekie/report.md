# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-9900669ff100a76f823393347823c9a32d5a895413c29d47a5aa0d8d4ed47a88`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `92ff817b4d4d79d31601e33cebb1380832b0ec30eaafb87791f915753c02de8f`
- Inputs SHA-256: `c3184faa5048f8f82afc91d25a1c693140a8dac49221d823a04fc00c1a2e23e3`
- Body SHA-256: `caee7eb0880790bfe75aec0f93e321681647f5239f9ff078c7f65c2b8b264e3f`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=11, candidate_assumptions=8, price=25
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Open Goals

5 open: broken_premise=3  unproved_assumption=2

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | supply a reviewed bridge granting `ontology.cold_dark_matter`, `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | supply a reviewed bridge granting `calibration.dovekie_split` for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 2 burn-down targets, 1 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
