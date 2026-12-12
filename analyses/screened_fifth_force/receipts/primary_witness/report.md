# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-1eb7c4400612709e86aa6735029e0ced967086188ab64f6f230152b3bd245683`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `fcd6fb89bbdbafea8e20141323bfec6579120a29a26c4c48ede383b22effaf3f`
- Inputs SHA-256: `085eb539cd5e9f667ea040484268ec18a7b4f29ac9d4bbe9ff978dd24500b5b3`
- Body SHA-256: `200dcabe8c8d8d2d9acf5425c1b349f2e865f2bc8fd6727b7b0ded9ff9f45450`

## Experiment `primary_witness`

Theory `screened_fifth_force`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `x`.
Witness SHA-256 `2b31f6a238bd79b291f4fc8c6668f6ffe283dd2967476b6f699501b89690148a`.

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- empirical `agreement`
- scope `complete`
- surplus `accommodation`
- domain `screened_fifth_force  declared_domain`
- profiled `M_B in [-19.6 mag, -19.1 mag]`
- profiled `b in [0.0214, 0.0234]`
- profiled `bc in [0.13, 0.15]`
- profiled `delay in [0.2 Gyr, 0.4 Gyr]`
- profiled `little_h in [0.6, 0.8]`
- profiled `x in [0, 0.35]`
- proposed `M_B = -19.408 mag`
- proposed `b = 0.02238`
- proposed `bc = 0.1398`
- proposed `delay = 0.25 Gyr`
- proposed `little_h = 0.6834`
- proposed `x = 0.032`
- witness `verified assignment in std.cosmology.expansion::global_joint`
- verified `M_B = -2426/125 mag`
- verified `b = 1119/50000`
- verified `bc = 699/5000`
- verified `delay = 1/4 Gyr`
- verified `little_h = 3417/5000`
- verified `x = 4/125`
- premises `open=11`
- baseline `flat_lcdm_background  accommodation`
- readers `x  [pantheon_plus_calibrator_mb]`
- core `pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed`
- accommodated `x`
- relabeled `calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric`
- Results are conditional on the recorded premises and apply to the declared domain.
- Agreement alone does not establish independent predictive power.
- Complexity free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Study admission `within_limits`
  - std.cosmology.expansion  price <= 12  actual=7  met
  - std.cosmology.expansion  free_parameters <= 4  actual=1  met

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=3835996573800971074974706361732825201/42535295865117307932921825928971026432 dimensionless (~0.090184))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=30660602228239224382362110279637088751/2658455991569831745807614120560689152 dimensionless (~11.533237))  by consistency_graph  [assumptions=17, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=547009354041330029194946362316225985190481/87112285931760246646623899502532662132736 dimensionless (~6.279359))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  by consistency_graph  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=7263861502424064609879304468750482990218185831/1973827947540204899400563406250000000000000000 dimensionless (~3.680088))  by consistency_graph  [assumptions=16, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[131416037188986408205/2305843009213693952, 1051328297511891265643/18446744073709551616] (~[56.992621, 56.992621]))  by consistency_graph  [assumptions=88, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=161522927228819292798067699087409228007/680564733841876926926749214863536422912 dimensionless (~0.237337))  by consistency_graph  [assumptions=11, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[4330766030371999/144115188075855872, 8661532060744041/288230376151711744] (~[0.030051, 0.030051]))  by consistency_graph  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[596770924735485/17592186044416, 4774167397883959/140737488355328] (~[33.9225, 33.9225]))  by consistency_graph  [assumptions=10, ontology=1]
