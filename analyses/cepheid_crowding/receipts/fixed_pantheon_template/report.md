# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-96bbf150f5e162d1a5805f4fcd98702402b391cdc6537592fc627a22424559f7`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `e74be30bba9c054553a6ecd947981b6253155d7bfb5ece4d9919f6cd682b9428`
- Inputs SHA-256: `1992ba0a4d13d81bf57547f1285a6a4f0279425689366c7977ad15220c8a3cb6`
- Body SHA-256: `21ea4ed6324131a47d538f3cab03c807de0056fb74a17a23206ce0b23edba2db`

## Audit Summary

- Status: `accommodation`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=6, price=6
- Fixed Parameters: `fraction = 1`
- Accommodation: fraction only fit conflict core [pantheon_plus_calibrator_mb, pantheon_plus_disjoint_sn, planck_pr4_camspec_compressed] relabeling [calibration.lmc_deb_sb, calibration.ngc4258_maser_disk, calibration.pantheon_cepheid_distances, calibration.shoes_2022_baseline, calibration.sn_standardization, stat.anchor_systematic_gaussian, stat.gaussian_compressed, stat.gaussian_geometric]

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248615089043372719139221/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=17, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1082997531184062604061/18446744073709551616, 33843672849501956377/576460752303423488] (~[58.709414, 58.709414]))  [assumptions=96, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6686758918909643/4503599627370496, 3343379459455109/2251799813685248] (~[1.484759, 1.484759]))  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
