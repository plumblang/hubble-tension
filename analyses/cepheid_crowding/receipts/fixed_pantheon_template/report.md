# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-a9bac76ac263c39487696c6aaf17045e9d012e412c2b364c12c1a46a4c2f3f38`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `df706aee733b718f353278c056cbd0bcc7a2ed081ef91d6b733aef66274ecbcd`
- Inputs SHA-256: `a5589ecd38bed021102ff4d3d0ca29417d81e03cbf8b7e3d075f2d8b52623922`
- Body SHA-256: `95c0e9b01c92c4a7283008c10e288c5a0b0feb5a736188f07ae9ee402529e493`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=6, price=6
- Fixed Parameters: `fraction = 1`
- Accommodation: fraction only fit conflict core [pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric]

## Open Goals

12 open: unproved_assumption=12

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `unproved_assumption` | `numeric.gl8_quadrature` | `NumericalApproximation` | — |
| `unproved_assumption` | `regime.bbn_equivalent_radiation` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.blackbody_photon_gas` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.cand.fixed_pantheon_crowding_template` | `RegimeApproximation` | — |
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
| `postulates` | 2 |
| `empirical_floor` | 19 |
| `open_premises` | 12 |
| `tested_domain` | 63 |

Open premises: `numeric.gl8_quadrature`, `regime.bbn_equivalent_radiation`, `regime.blackbody_photon_gas`, `regime.cand.fixed_pantheon_crowding_template`, `regime.early_cmb_compression`, `regime.fields_central_rates`, `regime.hyrec_camb_epochs`, `regime.linearized_theta_star`, `regime.radiation_matter_drag`, `regime.single_momentum_neutrino`, `regime.stellar_clock`, `regime.template_near_fiducial`

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125166320811138112240716260726961950263/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248614990219625492012923/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273472491839812520992229446104494397612047/43556142965880123323311949751266331066368 dimensionless (~6.27862))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1082997531184062604061/18446744073709551616, 33843672849501956377/576460752303423488] (~[58.709414, 58.709414]))  [assumptions=96, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6686758918909643/4503599627370496, 417922432431855/281474976710656] (~[1.484759, 1.484759]))  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 1193138931002511/35184372088832] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
