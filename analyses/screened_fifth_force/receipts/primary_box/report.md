# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-bb8066b0ebba88f8d79dc9a96624e78c6b89887f68cb8eb81fea6457159d0472`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `70a857748979baa8b2d7ebc47683c5300e35b00d590be98c0bbbf33def606cba`
- Inputs SHA-256: `5ac0648a242eb9dccb32711959474ab75c628f6125c8801212f2e0282cb19bbb`
- Body SHA-256: `1527616459ad2aea0c87def355418eb483c4dcecb0516e199d0486ad66efabe9`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=7, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1128459940785175534141/18446744073709551616, 1148537272982409697725/18446744073709551616] (~[61.173936, 62.26233]))  [assumptions=54, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2.hi=1957781775032722693069113322713595971099853515625/3552267495823365559537619647858865041600495484928 dimensionless (~0.551136))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
