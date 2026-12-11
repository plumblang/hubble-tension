# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-b86c4be0a0703e1b40a372ba291135e576b59e9fb400b01305b6f444f0d0117a`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `1a48610ef82875f9f4fb7700e7477740bea67bca16267f3da0ae5f59afa44b8b`
- Inputs SHA-256: `842a2b978faebc6a4d82d12a1bd2b3357ec669f2100d8674bad9a99a8fb2d329`
- Body SHA-256: `240e71a182eb89a45c1a8aad483a63cf34b8eb308f5bb6e4158f3fbdb5e1ed66`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=250332641625451829110080657465370424437/2722258935367507707706996859454145691648 dimensionless (~0.091958))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065711077556857105277996669355/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273472491839812520992229446104494397612047/43556142965880123323311949751266331066368 dimensionless (~6.27862))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=384524593647604221505693963306815358681/340282366920938463463374607431768211456 dimensionless (~1.130016))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[135374691398003549967/2305843009213693952, 1082997531184028399739/18446744073709551616] (~[58.709414, 58.709414]))  [assumptions=96, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=324558208603815608030919166601677354793/1361129467683753853853498429727072845824 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6686758918909643/4503599627370496, 417922432431855/281474976710656] (~[1.484759, 1.484759]))  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[596569465501225/17592186044416, 4772555724009879/140737488355328] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
