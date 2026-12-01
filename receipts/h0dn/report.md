# Plumb Receipt: `ladder/h0dn_network.plumb`

- Attempt: `attempt-b49c72001060`
- Target: `ladder/h0dn_network.plumb`
- IR SHA-256: `b49c72001060077d88bd3f52fb847ff02f0d5b7c2e56cb54a3a1113f99049021`
- Inputs SHA-256: `0cec6708800aff357defe6770860c81fffe1c470c67fd200af04345751a407de`
- Body SHA-256: `3f10a307bdaec0be2ba8665ab48a4fbfc429e52821690a53249b72bbb9f1ebd4`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 21 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 13 |

## Findings

  - v00_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,cmb_spa_h0dn]; joint chi2 >= 195938/3893  [assumptions=15, ontology=4]
  - v00_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,cmb_spa_h0dn]; joint chi2 >= 195938/3893  [assumptions=15, ontology=4]
  - v00_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,desi_bbn_h0]; joint chi2 >= 249001/9925  [assumptions=15, ontology=4]
  - v00_desi_bbn_h0_5sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,desi_bbn_h0]; joint chi2 >= 249001/9925  [assumptions=15, ontology=4]
  - v08_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v08,cmb_spa_h0dn]; joint chi2 >= 277729/18125  [assumptions=14, ontology=4]
  - v08_cmb_spa_h0dn_5sigma          COMPARED(chi2=277729/18125 dimensionless)  [assumptions=14, ontology=4]
  - v08_desi_bbn_h0_3sigma           COMPARED(chi2=20000/2533 dimensionless)  [assumptions=14, ontology=4]
  - v08_desi_bbn_h0_5sigma           COMPARED(chi2=20000/2533 dimensionless)  [assumptions=14, ontology=4]
  - v12_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v12,cmb_spa_h0dn]; joint chi2 >= 341056/9689  [assumptions=14, ontology=4]
  - v12_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v12,cmb_spa_h0dn]; joint chi2 >= 341056/9689  [assumptions=14, ontology=4]
  - v12_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v12,desi_bbn_h0]; joint chi2 >= 208849/11828  [assumptions=14, ontology=4]
  - v12_desi_bbn_h0_5sigma           COMPARED(chi2=208849/11828 dimensionless)  [assumptions=14, ontology=4]
  - v13_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v13,cmb_spa_h0dn]; joint chi2 >= 383161/33625  [assumptions=15, ontology=4]
  - v13_cmb_spa_h0dn_5sigma          COMPARED(chi2=383161/33625 dimensionless)  [assumptions=15, ontology=4]
  - v13_desi_bbn_h0_3sigma           COMPARED(chi2=60516/8941 dimensionless)  [assumptions=15, ontology=4]
  - v13_desi_bbn_h0_5sigma           COMPARED(chi2=60516/8941 dimensionless)  [assumptions=15, ontology=4]
  - v99_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,cmb_spa_h0dn]; joint chi2 >= 3645/49  [assumptions=15, ontology=4]
  - v99_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,cmb_spa_h0dn]; joint chi2 >= 3645/49  [assumptions=15, ontology=4]
  - v99_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,desi_bbn_h0]; joint chi2 >= 37538/1033  [assumptions=15, ontology=4]
  - v99_desi_bbn_h0_5sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,desi_bbn_h0]; joint chi2 >= 37538/1033  [assumptions=15, ontology=4]
  - variants_share_observations      BLOCKED(UnknownDatasetDependence): `h0dn_v00` and `h0dn_v12` both read the shared lineage origin `h0dn_shared_sample`, so the joint comparison would count it twice  [assumptions=14, ontology=4]
