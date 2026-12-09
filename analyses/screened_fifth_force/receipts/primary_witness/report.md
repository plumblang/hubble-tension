# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-329babbab8972d1b69e60e58bbf3ac3dc77f1d75f42371e6a375d1bd6da630c9`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `fe1adb1c44fa1721c03636ed3cf992a0c6e933ae5eacf3b4641640a7c7ee03dd`
- Inputs SHA-256: `9e4383d09ec61ae0c912d114a278a3512addc677bc0116d0705f3c28268dceb0`
- Body SHA-256: `b0249f82dd793057569100cff4335e8c9812a17a29db45d3781870402c5f6ce0`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Accommodation: x only fit conflict core [pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric]

## Open Goals

11 open: unproved_assumption=11

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.early_cmb_compression` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.fields_central_rates` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.hyrec_camb_epochs` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.linearized_theta_star` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.radiation_matter_drag` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.single_momentum_neutrino` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.template_near_fiducial` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 3 |
| `empirical_floor` | 20 |
| `open_premises` | 11 |
| `tested_domain` | 54 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=245503780720119355792487498053458893181/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=245284817825951069002948891213941166425/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=17, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=547009354041330029194946362316225985190481/87112285931760246646623899502532662132736 dimensionless (~6.279359))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=7263861502424064609879304468750482990218185831/1973827947540204899400563406250000000000000000 dimensionless (~3.680088))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[262832074377980977765/4611686018427387904, 1051328297511923911063/18446744073709551616] (~[56.992621, 56.992621]))  [assumptions=88, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=161522927228819292798067699087409228007/680564733841876926926749214863536422912 dimensionless (~0.237337))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[4330766030371999/144115188075855872, 8661532060744041/288230376151711744] (~[0.030051, 0.030051]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 4774167397884123/140737488355328] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
