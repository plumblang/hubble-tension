# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-f72c23ab8bf0df0d77e18824cee369cc9c402b4a0c7005c23245c12ccb00d456`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `f62ad67c97963c097df249e8f5d465ca83a8f4d6f9a830551889bed7287436bf`
- Inputs SHA-256: `46de1f12f8342df613afc202ca62b386ec4f94514e8ba03144fa5cf183a1f57a`
- Body SHA-256: `2805ffcd4af2d97b7bd4f2574aa29b4b281ed55145eeb56bd975bf8fca43499f`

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
  - std.cosmology.hubble_backbone::deuterium COMPARED(chi2.hi=46408869991672584235122607256608166888427734375/8563486156235759286349715816696970818296479744 dimensionless (~5.41939))  [assumptions=9, ontology=1]
  - std.cosmology.hubble_backbone::early COMPARED(chi2=17848261402260848922938421665645470839/4934569868850512248501408515625000000 dimensionless (~3.616984))  [assumptions=14, ontology=1]
  - std.cosmology.hubble_backbone::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [early_cmb_gaussian,mb_projection,pantheon_disjoint_sn] force pantheon_disjoint_sn above its budget  [assumptions=75, ontology=2]
  - std.cosmology.hubble_backbone::helium COMPARED(chi2=81/289 dimensionless)  [assumptions=9, ontology=0]
  - std.cosmology.hubble_backbone::ladder COMPARED(chi2=0 dimensionless)  [assumptions=12, ontology=0]
  - std.cosmology.hubble_backbone::sn_shape COMPARED(chi2=[4772555724009965/140737488355328, 4772555724010881/140737488355328] (~[33.911048, 33.911048]))  [assumptions=8, ontology=0]
