# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-ca41f2a8ac12994e05ae5bb9c98b5e2b4505e2c4a92f6cf27ac1f8c6cd6662b5`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `c3242975058d385898ea83a72ea85595ad614cc3af80529f0e34e9acf0ea7957`
- Inputs SHA-256: `d6683fe2637b4cb20fb72ef2973edf04908aac991bb9c5027e45e5970513d1d6`
- Body SHA-256: `c2cdbdbe90950610c95fd9f827335dd6520e8de7f45b734afebbff21a16f79df`

## Experiment `parthenope_at_claim`

Theory `pmf_baryon_clumping_parthenope`.
Published fit `jedamzik_pmf_shoes_medians`.
Unfixed coordinates `M_B`, `delay`.
Witness SHA-256 `c988645442da9d67f5b87004e2f77b744b211af48d5e1e9c49fcae243a186ee4`.

## Audit Summary

- Status: `contradicted`
- Next Action: `review_slice`
- Also: `incomplete`
- empirical `conflict`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping_parthenope  fixed_slice`
- fixed `b = 0.02279`
- fixed `bc = 0.14199`
- fixed `little_h = 0.6993`
- fixed `pmf = 9.6e-16 T`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- proposed `M_B = -19.364 mag`
- proposed `delay = 0.3 Gyr`
- missing premises `ontology.standard_bbn_recombination, regime.early_cmb_compression, regime.template_near_fiducial`
- conflicts `std.cosmology.expansion::global_joint`
- premises `open=7`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=1, numeric_literals=31, dropped_assumptions=10, candidate_assumptions=9, price=42
- Study admission `rejected`
  - std.cosmology.expansion  price <= 12  actual=42  exceeded
  - std.cosmology.expansion  free_parameters <= 4  actual=1  met

## Open Goals

9 open: broken_premise=2  unproved_assumption=7

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion::bao / desi_dr2_bao` | `regime.template_near_fiducial` | grant `regime.template_near_fiducial` through a reviewed prediction or rule for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion::early / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | grant `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` through a reviewed prediction or rule for `planck_pr4_camspec_compressed` |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.cand.mhd_endpoints` | `RegimeApproximation` | — |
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

Open premises: `numeric.gl8_quadrature`, `regime.cand.mhd_endpoints`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.pisanti_2021_standard_fit`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=284455441271777979457560675483463868921/170141183460469231731687303715884105728 dimensionless (~1.671879))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4482776503689317181751994467397877213579751/696898287454081973172991196020261297061888 dimensionless (~6.432469))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2=68903681829848564266189090263049352586479673123539836609/9000000000000000000000000000000000000000000000000000000 dimensionless (~7.655965))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  by consistency_graph  [assumptions=11, ontology=2]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): core [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn]: pantheon_plus_disjoint_sn exceeds its budget over the remaining parameter domain  by consistency_graph  [assumptions=65, ontology=1]

Minimal assumption sets intersecting every detected conflict core. Relaxing a set still requires a new consistency check.

- calibration.lmc_deb_sb

- calibration.ngc4258_maser_disk

- calibration.pantheon_cepheid_distances

- calibration.pantheon_disjoint

- calibration.shoes_2022_baseline

- calibration.sn_standardization

- numeric.gl8_quadrature

- ontology.cand.batchelor_pmf

- stat.anchor_systematic_gaussian

- stat.gaussian_compressed

- stat.gaussian_geometric

- stat.pantheon_calibrator_shape

- std.cosmology.expansion::global_joint::box.M_B

- std.cosmology.expansion::global_joint::box.bc

- std.cosmology.expansion::global_joint::box.little_h

  - std.cosmology.expansion::helium  COMPARED(chi2.hi=11966347453778754598671398530263395935822595529769/41247458319202240562584464517090409441461377433600 dimensionless (~0.290111))  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[164125396921/9223372036854775808, 328250793843/18446744073709551616] (~[1.7795e-8, 1.7795e-8]))  by consistency_graph  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[612924355835909/17592186044416, 4903394846687355/140737488355328] (~[34.840716, 34.840716]))  by consistency_graph  [assumptions=10, ontology=1]
