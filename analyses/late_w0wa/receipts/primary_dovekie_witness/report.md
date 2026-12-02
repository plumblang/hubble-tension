# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-579b25aca18d564ed402c16ac5ee992e69b8bac6f12bb984eb319c0eabbc24f2`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `bf273ab337c9e58b5951b1ee4a40284dff5e1919ea613a45edbc7b987bda93ff`
- Inputs SHA-256: `9c8a7b80763afdf5474a150566bc6bc18d460b3a7ad456c66d210837dd0ee31f`
- Body SHA-256: `d61feb06af2e6252c458dcd4ea06133a801c151dd65f08450adaee2cf8f26bc3`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=4, candidate_assumptions=18, price=24
- Limits Exceeded: limit price <= 12
- Unused Parameters: des_offset
- Unsatisfied Conditioning: regime.early_cmb_compression

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 7 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=337350806874120805159107881669127464167/680564733841876926926749214863536422912 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4737397614280319109706067474879885707549614421/713623846352979940529142984724747568191373312 dimensionless (~6.638508))  [assumptions=15, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=13321472190384640163691497113609871685354833599561/36940179500808493768231963383265554446276625876900 dimensionless (~0.360623))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_disjoint_sn,shoes_2022_mb_marginal] force pantheon_plus_disjoint_sn above its budget  [assumptions=90, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=429401284/52195879674375 dimensionless (~8.2267e-6))  [assumptions=19, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
