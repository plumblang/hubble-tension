# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-3da98d7b63b30de1587fbba3d2cf3a921f9f6bf18bfd284c15cabfeff4efaf7d`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `ea4a93c1434d52b63fa84a9f5d21a17d50f5ac63dac8a20b970f017d4f4bc264`
- Inputs SHA-256: `2dbd5baf9af23a8da0ce40bc6b1f592a8aac9d5e84ce13621eeeea55bec0efad`
- Body SHA-256: `4e0054542459a1209853abe85d64bf8a187febd0894915d606121fdcaf17374b`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=3, price=7
- Accommodation: x only fit conflict core [early_cmb_gaussian, mb_projection, pantheon_disjoint_sn] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_geometric, stat.r22_gls_projection]

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 7 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=245503780720119355792494353108200418149/2722258935367507707706996859454145691648 dimensionless (~0.090184))  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=245284817825951069003124908253517299801/21267647932558653966460912964485513216 dimensionless (~11.533237))  [assumptions=16, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=273504677020665014597476797203946894186237/43556142965880123323311949751266331066368 dimensionless (~6.279359))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=112767640158593919909961719902853952785185/12292700505018901992614407693472626638848 dimensionless (~9.173545))  [assumptions=22, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1123597191399085342547/18446744073709551616, 1151067111507183065441/18446744073709551616] (~[60.910326, 62.399473]))  [assumptions=73, ontology=3]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=1021603675796406408677680132477938833343505859375/606253652620521055494420419901246300433151229427712 dimensionless (~0.001685))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
