# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-e1c3f07122da858a4ea8ab38df1178340038a071643de1b743a4be4759d6e9b0`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `66c92eb821a900f94a901cdba4fce540f37c729b5860e502bd9a9df56f211f7d`
- Inputs SHA-256: `48837d14a942f6fa1d1928d38a3c677fc58aa3c713744bf9b3bee0219055414a`
- Body SHA-256: `01f089b86aafeecca36d5655a501d6ea1907fd62af52274c042cd76c714df812`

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
  - std.cosmology.expansion::early   COMPARED(chi2=7066037791995669177921420260719170675075666831/1973827947540204899400563406250000000000000000 dimensionless (~3.579865))  [assumptions=16, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[1081301211222244434725/18446744073709551616, 1108903608835152711337/18446744073709551616] (~[58.617456, 60.113785]))  [assumptions=94, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=11, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[6686758918909643/4503599627370496, 3343379459455109/2251799813685248] (~[1.484759, 1.484759]))  [assumptions=15, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=10, ontology=0]
