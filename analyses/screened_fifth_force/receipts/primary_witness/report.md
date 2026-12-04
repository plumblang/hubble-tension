# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-09ba21bfaa504d7eb754a3042cd8261360c4e3226fc5dfb5df60ead34a430a46`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `6b090ec08c1bd06898e764b4df51951a187b4bbd52c9b5a536d7dd3dd291371f`
- Inputs SHA-256: `394f097c7debc0be5239277f8037f4b544faf887261d7b49ead5169b169ca634`
- Body SHA-256: `fcf6e98061fdc04de589e3ef3d6f5bb46555ceeb882a3d7acb06fb92746d2ecc`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Accommodation: x only fit conflict core [pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric]

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=15330301114121941812691994737970477173/1329227995784915872903807060280344576 dimensionless (~11.533237))  [assumptions=17, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=7263861502424064609879304468750482990218185831/1973827947540204899400563406250000000000000000 dimensionless (~3.680088))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[262832074377980977765/4611686018427387904, 1051328297511923911063/18446744073709551616] (~[56.992621, 56.992621]))  [assumptions=88, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10024774204846715999508748703992156684135331327428249/42238633893016341541946590056719752448599345775364100 dimensionless (~0.237337))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[4330766030371999/144115188075855872, 4330766030372377/144115188075855872] (~[0.030051, 0.030051]))  [assumptions=15, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
