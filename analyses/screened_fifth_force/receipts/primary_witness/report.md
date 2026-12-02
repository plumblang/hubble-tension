# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-5ae2d3344bacba24766ab70bbf81455de7126e67e92b0e3428264ef3a53e8b8a`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `e7f33b4dbe98ca327b774d49e03be64c0486b741f6405a7c2c57484b8863a542`
- Inputs SHA-256: `40d708c318747b91a7c70f0dfb5878f461ad54a7b65a77cb3055fdbefe2f9f73`
- Body SHA-256: `c5bdc4eff96c0caf6a2f526c754b414645e2f33d7ff53a122ed245b7193be037`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=7
- Accommodation: x only fit conflict core [early_cmb_gaussian, mb_projection, pantheon_disjoint_sn] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_geometric, stat.r22_gls_projection]

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=245284817825951069003124908253517299801/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=16, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=2054420680691403219513090729886887066278076171875/1644189341997265782979145436805818397112924110848 dimensionless (~1.249504))  [assumptions=12, ontology=2]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=293665930973025627526413479355912874599/78953117901608195976022536250000000000 dimensionless (~3.719498))  [assumptions=16, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1050415138971209983005/18446744073709551616, 1077885059079307705899/18446744073709551616] (~[56.943119, 58.432266]))  [assumptions=84, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=10024774204846715999508748703992156684135331327428249/42238633893016341541946590056719752448599345775364100 dimensionless (~0.237337))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=1021603675796406408677680132477938833343505859375/606253652620521055494420419901246300433151229427712 dimensionless (~0.001685))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
