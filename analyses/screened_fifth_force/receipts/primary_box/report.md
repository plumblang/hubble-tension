# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-0d3153e7f0f24cb31860ad38a036c8dab23ebdc2bc8a32c532adb676eada6db5`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `a4514fae5d3c2361fde84ce7aa43dedb3a469a7499bb9a0ddcb6920b3f70331d`
- Inputs SHA-256: `9e34057b7b053ae95fd2ea6cd67922c86ad7c6d009d564dbc1c16607525ad92a`
- Body SHA-256: `14765b3686423d33d989d02691555a31a9c57d9f5802cad998ddb0476798fbee`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=7, price=7
- Accommodation: x only fit conflict core [pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric]

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=415122067111000208007308975428564309631/340282366920938463463374607431768211456 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837201241/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=7, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=337656741295306246536339486457633670459/340282366920938463463374607431768211456 dimensionless (~0.992284))  [assumptions=7, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1118293160856464490733/18446744073709551616, 69893322553529030671/1152921504606846976] (~[60.622794, 60.622794]))  [assumptions=58, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=326410641355956353401983729629797496529/1361129467683753853853498429727072845824 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8636137871882837/18014398509481984, 8636137871883645/18014398509481984] (~[0.479402, 0.479402]))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
