# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-f7bd08919153c5fdd4e331ea5854556c7a3837409144b4494cf44443327aaace`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `b62fb19730c05d37f3a128b6509792be32c132fee5db15af65c6983fd57ec648`
- Inputs SHA-256: `20577c2d170d813b9117db20466eb166d0b335864801448784bb6b75fce585b1`
- Body SHA-256: `5354dc13aa8c15fe9599e650c817b22d700404f97b4e2e201d1c2d4cc3c2a44f`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=7, ontology=2]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[1128459940785175534141/18446744073709551616, 1148537272982409697725/18446744073709551616] (~[61.173936, 62.26233]))  [assumptions=54, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=1957781775032722693069113322713595971099853515625/3552267495823365559537619647858865041600495484928 dimensionless (~0.551136))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
