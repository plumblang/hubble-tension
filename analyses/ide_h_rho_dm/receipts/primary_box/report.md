# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-ac7373cf6529dc428702995cb3e1ad6a8bdeca785e577fd3797d74cfddffe248`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `686a79abd52a9e275d6f411834c5b7dfe93829fd166114b158ef628c0c9751db`
- Inputs SHA-256: `fbc76e802056b4ca4e140318c6df9db90e7d96264db7dc9221b93df3e87883a6`
- Body SHA-256: `491b55d10db5ff3f08b42c37d8795aa5a41e37b3e427c6266e746fd74e9f8b9a`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=15, candidate_assumptions=9, price=103
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unsatisfied Conditioning: calibration.primordial_deuterium_fit, calibration.primordial_helium_fit, ontology.cold_dark_matter, regime.early_cmb_compression

## Open Goals

9 open: broken_premise=4  unproved_assumption=5

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | grant `ontology.cold_dark_matter`, `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::deuterium / cooke_2018_dh` | `calibration.primordial_deuterium_fit` | grant `calibration.primordial_deuterium_fit` through a reviewed prediction or rule for `cooke_2018_dh` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion::helium / aver_2021_yp` | `calibration.primordial_helium_fit` | grant `calibration.primordial_helium_fit` through a reviewed prediction or rule for `aver_2021_yp` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 4 |
| `compared` | 4 |
| `conflict` | 1 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 18 |
| `open_premises` | 5 |
| `tested_domain` | 21 |

Open premises: `numeric.gl8_quadrature`, `regime.cand.ide_late_dust`, `regime.early_cmb_compression`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=213306979112270510427718566398883474363/680564733841876926926749214863536422912 dimensionless (~0.313426))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2195128416900502624906424251165305688670615/348449143727040986586495598010130648530944 dimensionless (~6.29971))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium BLOCKED(IncompatibleConditioning): `cooke_2018_dh` is conditioned on `absorber_deuterium_fit` requiring `calibration.primordial_deuterium_fit`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=39, ontology=1]
  - std.cosmology.expansion::helium  BLOCKED(IncompatibleConditioning): `aver_2021_yp` is conditioned on `nebular_helium_fit` requiring `calibration.primordial_helium_fit`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[2326381014246621/70368744177664, 4652762028493323/140737488355328] (~[33.059863, 33.059863]))  [assumptions=10, ontology=1]
