# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-2c2ca2b0dffbb869995e220e47f4eda0505626d5289982117f193f16261b3f2c`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `41a3dbd5cbd2c81dbfeb1578310ea2d20e5565a8e73eada897ced85cad72c4cf`
- Inputs SHA-256: `81d61b162d5a7e803982e55815957683212d40d4ee73d113f8667bdefbeccca2`
- Body SHA-256: `304c5d9de4b5a2ceb92c47e260d2738db3736c35479241c0bd04bc37d4d42967`

## Experiment `dovekie_at_claim`

Theory `late_g_transition_dovekie`.
Unfixed coordinates `M_B`, `des_offset`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition_dovekie  fixed_slice`
- fixed `little_h = 0.6736`
- fixed `om = 0.3153`
- fixed `prior_g = 0.88`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B`
- unused `M_B`
- missing premises `calibration.shoes_2022_baseline, calibration.sn_standardization, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=5, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=5, price=18
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=18  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=5  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 2 |
| `empirical_floor` | 10 |
| `open_premises` | 4 |
| `tested_domain` | 10 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.chandrasekhar_luminosity`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[3403542850544363/140737488355328, 6807085701088841/281474976710656] (~[24.183626, 24.183626]))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=13, ontology=1]
