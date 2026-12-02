# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-c7518dcbe7acb75493eea8fcd76f3bcd59ddadd187177b4e5d22bc6c2eebc841`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `c542413da96a0b08d0ef7e302862c5ce9e5d2b4e9027021c802de2bdc1c9cdaa`
- Inputs SHA-256: `f24176a17c02709c44fe894b432d5838a9b447d4cbcec3923cbbad108445bdc8`
- Body SHA-256: `626e8c9613eee01ecee054b6a8a1b59d5f368fb0e367fac3ad95b9bf7818aef5`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248615162548872328508963/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=8, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=10, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=17848261402260848922938421665645470839/4934569868850512248501408515625000000 dimensionless (~3.616984))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed,shoes_2022_mb_marginal] force pantheon_plus_disjoint_sn above its budget  [assumptions=74, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
