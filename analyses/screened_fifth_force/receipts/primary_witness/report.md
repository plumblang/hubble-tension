# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-fc7880ed129144075fb9623b868ad567195350ab5ef75040e1b26bc95c974555`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `9a458f5a696d44a04ef094c0512624a7beaadbf0490961322a8c100c8d6c29f8`
- Inputs SHA-256: `32b743ac0b0637bdb0939c5bf45f36828d5f858115689a71eda95c1a177d0a91`
- Body SHA-256: `01ed866b5b2bbe026369d80155c4e07d2ec0bf5d7b46ba4f839a55559e953f00`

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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=2126664584345896860801460516156802221685791015625/411047335499316445744786359201454599278231027712 dimensionless (~5.173771))  [assumptions=11, ontology=2]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=293665930973025627526413479355912874599/78953117901608195976022536250000000000 dimensionless (~3.719498))  [assumptions=16, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1123597191399085342547/18446744073709551616, 1151067111507183065441/18446744073709551616] (~[60.910326, 62.399473]))  [assumptions=85, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=11, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=1021603675796406408677680132477938833343505859375/606253652620521055494420419901246300433151229427712 dimensionless (~0.001685))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[1193541849471011/35184372088832, 149192731183905/4398046511104] (~[33.9225, 33.9225]))  [assumptions=10, ontology=1]
