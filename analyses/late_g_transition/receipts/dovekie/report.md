# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-bb5ba5eccb916f2314abf5a293051974da88569786059d9d13504ea38f3e1549`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `757f130f8101a8c7915ab25c1babc26b86c8dc9b3498ab2c75e6c5b1cef555e2`
- Inputs SHA-256: `e499a7587cfb378dec9676ad067729188e2ca31506b1e2006ed4d0cde47c8143`
- Body SHA-256: `e4329c00c2bb043ceade5f282102a7c215eb9f8d4d127f3ddb51fd6e78b0385f`

## Experiment `dovekie`

Theory `late_g_transition_dovekie`.
Unfixed coordinates `M_B`, `des_offset`, `little_h`, `om`, `prior_g`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition_dovekie  declared_domain`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6682, 0.679]`
- profiled `om in [0.308, 0.3226]`
- profiled `prior_g in [0.8, 1]`
- unprobed `M_B`
- unused `M_B`
- missing premises `calibration.shoes_2022_baseline, calibration.sn_standardization, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 4 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.chandrasekhar_luminosity`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6628810974921823/281474976710656, 414300685932621/17592186044416] (~[23.550267, 23.550267]))  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=1]
