# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-1ca8c9191520e8dcd6dc2eaa657ad5bd4b5d8b244cad6ad0ec8f71c087c157f5`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `53f13520ec2abe3d420d0c5c05984dee50cb373945ac5041e2b0830b1f127792`
- Inputs SHA-256: `d021f39ca97d6083f9fb4703d49facb94eec1d3063af0b59d5c48f3bce6f93ec`
- Body SHA-256: `55302c1b6f7a558f9a6592fe56d61160cba6e59950318c754152df6776748486`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=12, candidate_assumptions=1, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, ontology.cold_dark_matter
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Open Goals

5 open: broken_premise=3  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | grant `calibration.dovekie_split` through a reviewed prediction or rule for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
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
| `empirical_floor` | 10 |
| `open_premises` | 2 |
| `tested_domain` | 9 |

Open premises: `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=6, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=12, ontology=1]
