# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-91de7aae3573e6c1cb65042029c722d4770361e571c9edbba2e98b4ab5756976`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `63ff77749f4979a60a2388c36de9445c0aece6712fb95779897d1e6d8bded1ab`
- Inputs SHA-256: `9db3c9f1b10ee1e2be11e08828ceea3076e4ec7d50eb44421d9c908c631285c8`
- Body SHA-256: `c75ab01395b6a30be988d1fd9cbfe246fed19388a02c38c98195655785816b0d`

## Experiment `dovekie_at_claim`

Theory `sn_host_mass_step_dovekie`.
Published fit `sn_host_mass_step`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `des_offset`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `sn_host_mass_step_dovekie  fixed_slice`
- fixed `little_h = 0.73264`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `des_offset in [-1 mag, 1 mag]`
- unprobed `M_B, delay`
- missing premises `calibration.shoes_2022_baseline, calibration.sn_standardization, regime.r22_kinematic_q0j0`
- conflicts `std.cosmology.expansion.dovekie::bao_desi_dr2, std.cosmology.expansion.dovekie::dovekie_sn, std.cosmology.expansion.dovekie::global_joint`
- premises `open=7`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=1, numeric_literals=2, dropped_assumptions=4, candidate_assumptions=8, price=7
- Study admission `within_limits`
  - std.cosmology.expansion.dovekie  price <= 12  actual=7  met
  - std.cosmology.expansion.dovekie  free_parameters <= 4  actual=1  met

## Open Goals

8 open: broken_premise=1  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` | grant `calibration.shoes_2022_baseline`, `calibration.sn_standardization`, `regime.r22_kinematic_q0j0` through a reviewed prediction or rule for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `conflict` | 3 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 12 |
| `open_premises` | 7 |
| `tested_domain` | 12 |

Open premises: `numeric.gl8_quadrature`, `regime.blackbody_photon_gas`, `regime.hyrec_camb_epochs`, `regime.r22_kinematic_q0j0`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 67318082083559399206682696255985211995/2658455991569831745807614120560689152  by consistency_graph  [assumptions=14, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.cand.host_mass_reassignment

- calibration.codata_2022

- numeric.gl8_quadrature

- ontology.cold_dark_matter

- regime.blackbody_photon_gas

- regime.hyrec_camb_epochs

- regime.radiation_matter_drag

- regime.single_momentum_neutrino

- regime.template_near_fiducial

- stat.desi_dr2_lya_bao_shift

- stat.gaussian_compressed

- std.cosmology.expansion.dovekie::bao_desi_dr2::box.b

- std.cosmology.expansion.dovekie::bao_desi_dr2::box.bc

- std.cosmology.expansion.dovekie::bao_desi_dr2::box.little_h

  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  by consistency_graph  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=0]
