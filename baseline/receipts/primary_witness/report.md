# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-53702a5206f89d319aa2beeadb17adcbfb1793e352feb375d3e93165a2048e98`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `c8ed972583f02e5d77eef2c0917b2d5e071e6ec67d8765a8a15381ac66615ebb`
- Inputs SHA-256: `450bbd6e0917150275d2ce7280687a7a174c7069786703ed1ae61a6abee4c4cd`
- Body SHA-256: `b6754d3dc6678762bd4d27b9348fd10b6f0a732a89631d829c0308cce309388d`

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
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=14, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed] force pantheon_plus_disjoint_sn above its budget  [assumptions=75, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=9, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[328250793833/18446744073709551616, 164125396917/9223372036854775808] (~[1.7795e-8, 1.7795e-8]))  [assumptions=13, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
