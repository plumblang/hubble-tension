# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-4be243d4cf7165a6cd7f766cb08dea631880c71e4e770bf245378371abd2f614`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `fbe1a09585267df256598202dcc9b9702e0294c75d1cd69a171b91be832d7862`
- Inputs SHA-256: `4420882624ba723323240b77ddc48cda2a7da011b6b57c7bebb3f6e5008120bd`
- Body SHA-256: `22207cf8245bf25f07cb5674b76bc1df691abfc8808ab1ac191c31793020e37c`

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

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=9, ontology=0]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=246487564065750248615162548872328508963/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=8, ontology=0]
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=14864955176238123739596600207472481914499897892481/13154638780217017480898342267759387724789756877956 dimensionless (~1.130016))  [assumptions=10, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=17848261402260848922938421665645470839/4934569868850512248501408515625000000 dimensionless (~3.616984))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=74, ontology=2]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2.hi=629463174488907944940261176032847394687543621473641/2639837332428943396005405729093786204253528155750400 dimensionless (~0.238448))  [assumptions=9, ontology=0]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
