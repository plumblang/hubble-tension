# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-6595f1f5650556ca2e91951589601b06ecdbc3cd7fc7448d36968a4d03e06c73`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `619ca0a8eb7f69cfd30f160dae714fb036246ffe6483f7f545c98db181d017a9`
- Inputs SHA-256: `469dc3199cac964410cf4ccd0da39cebd9f49fb16b4108e366dbf0dcaebf3524`
- Body SHA-256: `e2b16e6a6680da1ae304820e10575dc7a5a4a7fab06ce050ac7bfe8a98075d8c`

## Experiment `dovekie`

Theory `local_void_kbc_dovekie`.
Unfixed coordinates `external`, `radius`, `strength`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `local_void_kbc_dovekie  declared_domain`
- unprobed `radius, strength, external`
- unused `external, radius, strength`
- missing premises `calibration.dovekie_split, calibration.shoes_2022_baseline, calibration.sn_standardization, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=5, dropped_assumptions=13, candidate_assumptions=1, price=21
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=21  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=3  met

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
| `tested_domain` | 0 |

Open premises: `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=1]
