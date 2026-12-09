# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-78014e88f0f02b4541a2a2c717697af16878796a0eef9bfc855e21706a6cdeb6`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `7176d838f26368ecf66ead2a5fae7d3903fc90ae913eb5f6f474849d1a05ebd2`
- Inputs SHA-256: `7e51acce029ff0791ccf4b653fcb59ec5a0ad0a377d06bf3b05893a1d1a8e29c`
- Body SHA-256: `d15bc6b4902c619d23b9cb0fc3bc54a43fd36f99c3323594dc3d0e4560acabf9`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=10, candidate_assumptions=14, price=21
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.endpoint_proxy` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.pisanti_2021_standard_fit` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 2 |
| `compared` | 6 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 19 |
| `open_premises` | 7 |
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.endpoint_proxy`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.pisanti_2021_standard_fit`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=248792363437424576344964058838944514629/170141183460469231731687303715884105728 dimensionless (~1.46227))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2213997744164861746721974593729916658341437/348449143727040986586495598010130648530944 dimensionless (~6.353862))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=4938476402013111714911639388919373575216745904299302881182931105216989907072037150290933004602345064667885757771647367127058737896113904649/1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000 dimensionless (~4.938476))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  [assumptions=65, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.recombination_mass

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.b

- std.cosmology.expansion::global_joint::box.cdm

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=378166603324657620329150526437705709083/1361129467683753853853498429727072845824 dimensionless (~0.277833))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2349133405662085/70368744177664, 4698266811324251/140737488355328] (~[33.383194, 33.383194]))  [assumptions=10, ontology=1]
