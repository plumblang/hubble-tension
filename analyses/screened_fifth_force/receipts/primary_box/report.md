# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-2f3a184d7ae5d0c7c97ff0e8d8a88f50d83d80c18096f78f0ff22902c3f13cfb`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `4dac9a4bce022a1123fbee70fc3123548062d16ea13d78284caff5f14326e34f`
- Inputs SHA-256: `3e3df8cdd593e8f43edab017eb372b524a73f07eb271d67daa21e458dd0a3e6b`
- Body SHA-256: `664d65e3a3974f5e262088d54db844635d0d22b23423e4f37219245b4f70d02f`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=31829021313185018924447852023613393037095/12292700505018901992614407693472626638848 dimensionless (~2.589262))  [assumptions=19, ontology=2]
  - std.cosmology.hubble_backbone::global_joint COMPARED(chi2=[581552442437555446829/9223372036854775808, 288185597232331509/4503599627370496] (~[63.052042, 63.990057]))  [assumptions=53, ontology=3]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2.hi=1957781775032722693069113322713595971099853515625/3552267495823365559537619647858865041600495484928 dimensionless (~0.551136))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
