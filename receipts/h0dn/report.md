# Plumb Receipt: `ladder/h0dn_network.plumb`

- Attempt: `attempt-36ede2d42c21`
- Target: `ladder/h0dn_network.plumb`
- IR SHA-256: `36ede2d42c2145f7aa643f05612dde18790e4478b28bab34a2c0f0209d40d0f7`
- Inputs SHA-256: `a345c65462a18a5479064b52dfaa653b71db3e3f085935292daf739814aa2693`
- Body SHA-256: `3cf53212ec5ed4411f91c2e60df9edbc2126034ec5b431737c1d0ac1edbbe0dc`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 32 |
| `blocked` | 2 |
| `compared` | 9 |
| `conditional_result` | 7 |
| `conflict` | 14 |

## Findings

  - baseline_dof                     CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - discarded_modes                  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_lmc_column                  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_m101_column                 CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_mode_printed                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_n3147_column                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_n4258_column                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - orthogonal_paths                 COMPARED(chi2=104976/4068425 dimensionless)  [assumptions=14, ontology=4]
  - orthogonal_paths_vs_planck       CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_o1,planck_abstract_h0]; joint chi2 >= 326041/10964  [assumptions=15, ontology=4]
  - orthogonal_witness               COMPARED(chi2=703942649/27271219600 dimensionless (~0.025813))  [assumptions=13, ontology=4]
  - v00_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,cmb_spa_h0dn]; joint chi2 >= 39175081/776981  [assumptions=15, ontology=4]
  - v00_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,cmb_spa_h0dn]; joint chi2 >= 39175081/776981  [assumptions=15, ontology=4]
  - v00_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,desi_bbn_h0]; joint chi2 >= 24890121/990881  [assumptions=15, ontology=4]
  - v00_desi_bbn_h0_5sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00,desi_bbn_h0]; joint chi2 >= 24890121/990881  [assumptions=15, ontology=4]
  - v00_v08_overlap                  BLOCKED(UnknownDatasetDependence): `h0dn_v00` and `h0dn_v08` both read the shared lineage origin `h0dn_shared_sample`, so the joint comparison would count it twice  [assumptions=14, ontology=4]
  - v08_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v08,cmb_spa_h0dn]; joint chi2 >= 27762361/1802116  [assumptions=14, ontology=4]
  - v08_cmb_spa_h0dn_5sigma          COMPARED(chi2=27762361/1802116 dimensionless)  [assumptions=14, ontology=4]
  - v08_desi_bbn_h0_3sigma           COMPARED(chi2=15992001/2016016 dimensionless)  [assumptions=14, ontology=4]
  - v08_desi_bbn_h0_5sigma           COMPARED(chi2=15992001/2016016 dimensionless)  [assumptions=14, ontology=4]
  - v12_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v12,cmb_spa_h0dn]; joint chi2 >= 8538084/242225  [assumptions=14, ontology=4]
  - v12_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v12,cmb_spa_h0dn]; joint chi2 >= 8538084/242225  [assumptions=14, ontology=4]
  - v12_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v12,desi_bbn_h0]; joint chi2 >= 5230369/295700  [assumptions=14, ontology=4]
  - v12_desi_bbn_h0_5sigma           COMPARED(chi2=5230369/295700 dimensionless)  [assumptions=14, ontology=4]
  - v13_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v13,cmb_spa_h0dn]; joint chi2 >= 38365636/3344525  [assumptions=14, ontology=4]
  - v13_cmb_spa_h0dn_5sigma          COMPARED(chi2=38365636/3344525 dimensionless)  [assumptions=14, ontology=4]
  - v13_desi_bbn_h0_3sigma           COMPARED(chi2=24245776/3558425 dimensionless)  [assumptions=14, ontology=4]
  - v13_desi_bbn_h0_5sigma           COMPARED(chi2=24245776/3558425 dimensionless)  [assumptions=14, ontology=4]
  - v99_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,cmb_spa_h0dn]; joint chi2 >= 45616516/608309  [assumptions=15, ontology=4]
  - v99_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,cmb_spa_h0dn]; joint chi2 >= 45616516/608309  [assumptions=15, ontology=4]
  - v99_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,desi_bbn_h0]; joint chi2 >= 30074256/822209  [assumptions=15, ontology=4]
  - v99_desi_bbn_h0_5sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v99,desi_bbn_h0]; joint chi2 >= 30074256/822209  [assumptions=15, ontology=4]
  - variants_share_observations      BLOCKED(UnknownDatasetDependence): `h0dn_v00` and `h0dn_v12` both read the shared lineage origin `h0dn_shared_sample`, so the joint comparison would count it twice  [assumptions=14, ontology=4]
