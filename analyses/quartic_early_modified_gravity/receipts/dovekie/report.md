# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-76557a713bea76119ea1a6bc8c9b8ba5468a86fbd8d134d3e064359bbe713d9e`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `8f55682083adeaa8025fc158b61b044bc94b95b600e1ac25ee5add3c6d064515`
- Inputs SHA-256: `6a4bb66b0e89fafab60efab6b30922731ea1e15391c834053e89dc14adbc2a0d`
- Body SHA-256: `f5308ea1e724a99b6366fbb4224210faf6e06d0f58ef3db59d5f5e680004a0dc`

## Experiment `dovekie`

Theory `quartic_early_modified_gravity_dovekie`.
Unfixed coordinates `b`, `cdm`, `initial_coupling`, `initial_field`, `little_h`, `log_potential_scale`, `neutrino_mass`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `quartic_early_modified_gravity_dovekie  declared_domain`
- unprobed `little_h, b, cdm, neutrino_mass, initial_field, initial_coupling, log_potential_scale`
- unused `b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass`
- missing premises `calibration.dovekie_split, calibration.shoes_2022_baseline, calibration.sn_standardization, ontology.cold_dark_matter, regime.r22_kinematic_q0j0, regime.template_near_fiducial`
- premises `open=2`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=12, dropped_assumptions=13, candidate_assumptions=2, price=32
- Study admission `rejected`
  - std.cosmology.expansion.dovekie  price <= 12  actual=32  exceeded
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=7  exceeded

## Open Goals

5 open: broken_premise=3  unproved_assumption=2

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | grant `calibration.dovekie_split` through a reviewed prediction or rule for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
