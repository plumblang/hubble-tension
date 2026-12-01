# Plumb Receipt: `ladder/h0dn_network.plumb`

- Attempt: `attempt-4a03973b4f0ab8efbe5c4a9b7634602086aa4c959dacb10c630f4a549bc8f5dd`
- Target: `ladder/h0dn_network.plumb`
- IR SHA-256: `6168934f8ffee456502bb5ca2bca5772c95e45e624673d518e79196ee97ffa9f`
- Inputs SHA-256: `892d641a72231a16b66c2505e975763b82d8f2f48f9dbade5222014a2877c92d`
- Body SHA-256: `668c9845bb32e2fe3a5485e9e5708f78f3c6b6273c7b24f164124958e7e98758`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 43 |
| `blocked` | 4 |
| `compared` | 11 |
| `conditional_result` | 12 |
| `conflict` | 16 |

## Findings

  - baseline_dof                     CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - discarded_modes                  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - h0dn_v00_h0_mb_pass              COMPARED(chi2=[119441432841919/18446744073709551616, 1866272388155/288230376151711744] (~[6.4749e-6, 6.4749e-6]))  [assumptions=10, ontology=1]
  - h0dn_v00_h0_mb_vs_planck_5sigma  CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_v00_h0_mb,planck_abstract_h0]; joint chi2 >= 67317943483378217413141897985032524385/2658455991569831745807614120560689152  [assumptions=16, ontology=4]
  - h0dn_v00_proj_183_lower          CONFLICT(CertifiedEnclosure): chi2 = [542148340344057773623/4611686018427387904, 2168593361427608476221/18446744073709551616] lies outside the declared acceptance budget  [assumptions=6, ontology=0]
  - h0dn_v00_proj_183_upper          COMPARED(chi2=[542148340344057773623/4611686018427387904, 2168593361427608476221/18446744073709551616] (~[117.559682, 117.559682]))  [assumptions=6, ontology=0]
  - h0dn_v00_proj_requires_disclosure BLOCKED(IncompatibleConditioning): `h0dn_v00_projected_residual` is conditioned on `h0dn_v00_range_proj` requiring `stat.h0dn_range_projection`, which the model does not grant  [assumptions=6, ontology=0]
  - h0dn_v00_proj_scalar_overlap     BLOCKED(UnknownDatasetDependence): `h0dn_v00_h0_mb` and `h0dn_v00` both read the literal value of `lmc_deb`, the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=14, ontology=4]
  - null_lmc_column                  CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_m101_column                 CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_mode_m1337_mw               CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_mode_n1015_mw               CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_mode_n1365_lmc              CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_mode_n3147_mw               CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_mode_printed                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_n3147_column                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_n4258_column                CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - null_space_combinatorial_dim     CONDITIONAL(ReviewedAnalytic): the exact rational comparisons hold on the declared inputs  [assumptions=0, ontology=0]
  - orthogonal_paths                 COMPARED(chi2=104976/4068425 dimensionless)  [assumptions=14, ontology=4]
  - orthogonal_paths_vs_planck       CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [h0dn_o1,planck_abstract_h0]; joint chi2 >= 326041/10964  [assumptions=15, ontology=4]
  - orthogonal_witness               COMPARED(chi2=703942649/27271219600 dimensionless (~0.025813))  [assumptions=13, ontology=4]
  - v00_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v00]; joint chi2 >= 39175081/776981  [assumptions=15, ontology=4]
  - v00_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v00]; joint chi2 >= 39175081/776981  [assumptions=15, ontology=4]
  - v00_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_bbn_h0,h0dn_v00]; joint chi2 >= 24890121/990881  [assumptions=15, ontology=4]
  - v00_desi_bbn_h0_5sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_bbn_h0,h0dn_v00]; joint chi2 >= 24890121/990881  [assumptions=15, ontology=4]
  - v00_v08_overlap                  BLOCKED(UnknownDatasetDependence): `h0dn_v00` and `h0dn_v08` both read the literal value of `ngc4258_maser`, so the joint comparison would count it twice  [assumptions=14, ontology=4]
  - v08_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v08]; joint chi2 >= 27762361/1802116  [assumptions=14, ontology=4]
  - v08_cmb_spa_h0dn_5sigma          COMPARED(chi2=27762361/1802116 dimensionless)  [assumptions=14, ontology=4]
  - v08_desi_bbn_h0_3sigma           COMPARED(chi2=15992001/2016016 dimensionless)  [assumptions=14, ontology=4]
  - v08_desi_bbn_h0_5sigma           COMPARED(chi2=15992001/2016016 dimensionless)  [assumptions=14, ontology=4]
  - v12_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v12]; joint chi2 >= 8538084/242225  [assumptions=14, ontology=4]
  - v12_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v12]; joint chi2 >= 8538084/242225  [assumptions=14, ontology=4]
  - v12_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_bbn_h0,h0dn_v12]; joint chi2 >= 5230369/295700  [assumptions=14, ontology=4]
  - v12_desi_bbn_h0_5sigma           COMPARED(chi2=5230369/295700 dimensionless)  [assumptions=14, ontology=4]
  - v13_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v13]; joint chi2 >= 38365636/3344525  [assumptions=14, ontology=4]
  - v13_cmb_spa_h0dn_5sigma          COMPARED(chi2=38365636/3344525 dimensionless)  [assumptions=14, ontology=4]
  - v13_desi_bbn_h0_3sigma           COMPARED(chi2=24245776/3558425 dimensionless)  [assumptions=14, ontology=4]
  - v13_desi_bbn_h0_5sigma           COMPARED(chi2=24245776/3558425 dimensionless)  [assumptions=14, ontology=4]
  - v99_cmb_spa_h0dn_3sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v99]; joint chi2 >= 45616516/608309  [assumptions=15, ontology=4]
  - v99_cmb_spa_h0dn_5sigma          CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [cmb_spa_h0dn,h0dn_v99]; joint chi2 >= 45616516/608309  [assumptions=15, ontology=4]
  - v99_desi_bbn_h0_3sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_bbn_h0,h0dn_v99]; joint chi2 >= 30074256/822209  [assumptions=15, ontology=4]
  - v99_desi_bbn_h0_5sigma           CONFLICT(CertifiedEnclosure): no shared assignment satisfies the declared budgets for core [desi_bbn_h0,h0dn_v99]; joint chi2 >= 30074256/822209  [assumptions=15, ontology=4]
  - variants_share_observations      BLOCKED(UnknownDatasetDependence): `h0dn_v00` and `h0dn_v12` both read the literal value of `lmc_deb`, so the joint comparison would count it twice  [assumptions=14, ontology=4]
