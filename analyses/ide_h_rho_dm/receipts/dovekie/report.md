# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-615c911a4114c40d4b6e7129e16d8a4c9370cfab3ffb078fa71acf03f4f3349e`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `beda27ff49ce96eb9c0be5c206d43df8ac163db6bf71ece5930e7ca15d37b11d`
- Inputs SHA-256: `5c57cc2cb567bda5a90e0c0cb25374151cd510bb5fee4dd165f671dd2e5a4727`
- Body SHA-256: `ade462e4e357c6f032ab60af65751f007a3b8d38d8e42545773733d07bb8bc67`

## Experiment `dovekie`

Theory `ide_h_rho_dm_dovekie`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `delta0`, `des_offset`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- Also: `unaffected`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `ide_h_rho_dm_dovekie  declared_domain`
- profiled `b in [0.02204, 0.02268]`
- profiled `cdm in [0.11591, 0.1185]`
- profiled `delta0 in [-0.00116, 0.00017]`
- profiled `des_offset in [-1 mag, 1 mag]`
- profiled `little_h in [0.6783, 0.693]`
- unprobed `M_B, delay`
- unused `delay`
- missing premises `calibration.shoes_2022_baseline, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=82, dropped_assumptions=10, candidate_assumptions=10, price=99
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=99  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=7  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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
| `empirical_floor` | 11 |
| `open_premises` | 4 |
| `tested_domain` | 6 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.ide_late_dust`, `regime.r22_kinematic_q0j0`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[909153520840851/35184372088832, 7273228166726929/281474976710656] (~[25.839697, 25.839697]))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=1]
