# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-88fbccbc649b7674408562c7b0351dc88bde2da77cf6bb0c92fe4cbea0deff3d`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `271c96b7307debe64c6a9acf181a1776882293413ea6bbd0dbbe85cb768f5afd`
- Inputs SHA-256: `8d1cc67fffeca2a50d1da622b2598c85157d502adae156d241cb32cd2c0486fb`
- Body SHA-256: `dee6e158d68fdd9376daac58e8228e0b62fdedcaf6bfc958e2cab1ad4babf7af`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=4, candidate_assumptions=8, price=8
- Also: `incomplete`
- Unsatisfied Conditioning: calibration.shoes_2022_baseline
- Fixed Parameters: `little_h = 0.73264`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_dr2_bao]; joint chi2 >= 269272328334229549231706010797326538933/10633823966279326983230456482242756608  [assumptions=14, ontology=1]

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

  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=0]
