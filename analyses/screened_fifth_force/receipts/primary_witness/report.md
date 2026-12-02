# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-4a8201a01c7cbbfd1863cd7fc94c79d06981b74b67237a4f34d56400673fda09`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `a44353d1ee5510d3dd58d5d82adabf63397df4693e6775550d07ad38c764ef12`
- Inputs SHA-256: `1609e5bc5f57328582e73b06b58b5ccb30ce37eb3ef90ef901b9b1efb2c5afb9`
- Body SHA-256: `15be87020e9dc97aefd6b0fc82a0387c869afaca391e97c4550e833232d225b3`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=7
- Accommodation: x only fit conflict core [pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed, shoes_2022_mb_marginal] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_geometric, stat.r22_gls_projection]

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=245284817825951069003124908253517299801/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  [assumptions=12, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=293665930973025627526413479355912874599/78953117901608195976022536250000000000 dimensionless (~3.719498))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1050415138971209983005/18446744073709551616, 1077885059079307705899/18446744073709551616] (~[56.943119, 58.432266]))  [assumptions=84, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=10024774204846715999508748703992156684135331327428249/42238633893016341541946590056719752448599345775364100 dimensionless (~0.237337))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2.hi=1021603675796406408677680132477938833343505859375/606253652620521055494420419901246300433151229427712 dimensionless (~0.001685))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
