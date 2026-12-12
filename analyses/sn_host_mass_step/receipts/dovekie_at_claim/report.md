# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-729f07a53b032c07b4fd83ef02cf26d8c5ec65aea7ab71d9671fbb872a388e7d`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `f5af79c7b71681f0ced992a2a5fb2b0a37cae9e09a5aed39684bb0e295244e03`
- Inputs SHA-256: `dbb048d45c5525c969a9264efddbb163c2b65ff5315e6e9a56fd95f8b4ce0d3a`
- Body SHA-256: `86873d8a7b6c1bd46a08617130238a123bab177fb6c7b409fb5931bfa2fc401c`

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
| `unproved_assumption` | `numeric.gl8_quadrature` | `numerical` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `regime` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `regime` | — |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` | `regime` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `regime` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `regime` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `regime` | — |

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
