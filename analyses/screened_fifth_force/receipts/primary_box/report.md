# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-460034a9061ae12a06b3859e1e1936d5780153421ea5fe40b7bc9ff14455d42a`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `15940dec3521aaac1bda4a75ff32b2a1b25868165065431362413b8b896809b3`
- Inputs SHA-256: `e191ff773949c8b3a0de79e60b0194bdf63dbb543fa264eb7828d97e34956868`
- Body SHA-256: `d9c254214b3c92fa2b67a5d3260fe145d91b99c8a7b2336efc91d38f4cd28744`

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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=130780676152973071648654721662122366998291015625/22835963083295358096932575511191922182123945984 dimensionless (~5.726961))  [assumptions=6, ontology=2]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[581552442437555446829/9223372036854775808, 288185597232331509/4503599627370496] (~[63.052042, 63.990057]))  [assumptions=54, ontology=3]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=5, ontology=1]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=1957781775032722693069113322713595971099853515625/3552267495823365559537619647858865041600495484928 dimensionless (~0.551136))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
