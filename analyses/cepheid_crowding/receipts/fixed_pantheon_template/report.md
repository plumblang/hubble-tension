# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-31127242069ea91f683089d7c7e29e7d70cf45bfbe511cc30c0af9ecf6d73228`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `eb37a1c742831f55b3f4217603e19b8d887253118255cbd9918350394bc23db6`
- Inputs SHA-256: `5d96997cf99a5f81889c19432c0f7ab0329f9a24e9a22bd0599eb11eac675eb5`
- Body SHA-256: `aab869e6f000b76d4b5249f2b4ca5a0d0af0a6a9f602856d50b8586a1e2365e1`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=3, price=5

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 9 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=246487564065750248615162548872328508963/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=10, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=17848261402260848922938421665645470839/4934569868850512248501408515625000000 dimensionless (~3.616984))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[270496484561403879951/4611686018427387904, 1109588335858523796415/18446744073709551616] (~[58.654575, 60.150904]))  [assumptions=93, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6686758918909643/4503599627370496, 3343379459455109/2251799813685248] (~[1.484759, 1.484759]))  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
