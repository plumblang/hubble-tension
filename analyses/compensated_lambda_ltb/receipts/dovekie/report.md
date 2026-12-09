# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-147705b273a39c6f2806eec2775a4c2a3ece0d879977e0bc4ad53fa60ae292e6`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `9eeb17ee1ad6ad699370959ebb628f608300021e8e540eb8b3fa1626e2f55c2c`
- Inputs SHA-256: `30487e9ae0266972b3d2542e2f76a49251524bd025c1e1300e2b88ffcd1d835e`
- Body SHA-256: `6249b8c4146858ae4b0779c270279bdc04104947dc461e5f993681729c54efd5`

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

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | grant `calibration.dovekie_split` through a reviewed prediction or rule for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 11 |
| `open_premises` | 2 |
| `tested_domain` | 1 |

Open premises: `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
