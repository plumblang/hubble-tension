# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-698e157d266075f49007686c4c7babfcdb0ced67d5fac3c34b94075f41236dcd`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `67000fd949876729ad3b3569ef10f6451cfa7f93d8538b6b76cb77a898ea1bbc`
- Inputs SHA-256: `20763a683e5e16e0d49169c6e0a84548441303e3a269bcad6ab65cbcc25840e6`
- Body SHA-256: `d8b34271d5f0703e126189d0342c222308fe841ceb057c9204af39a39d122406`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=0, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 7 |
| `compared` | 6 |
| `conflict` | 1 |

## Findings

  - std.cosmology.hubble_backbone::age COMPARED(chi2.hi=125166320811138112240729712316246909537/1361129467683753853853498429727072845824 dimensionless (~0.091958))  [assumptions=9, ontology=0]
  - std.cosmology.hubble_backbone::bao COMPARED(chi2.hi=246487564065750248615162548872328508963/21267647932558653966460912964485513216 dimensionless (~11.58979))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::clocks COMPARED(chi2.hi=1093889967359250083968947659861236688252013/174224571863520493293247799005065324265472 dimensionless (~6.27862))  [assumptions=8, ontology=0]
  - std.cosmology.hubble_backbone::early COMPARED(chi2.hi=114526799245385925738784824438024771534743/12292700505018901992614407693472626638848 dimensionless (~9.316651))  [assumptions=20, ontology=1]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=65, ontology=2]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
