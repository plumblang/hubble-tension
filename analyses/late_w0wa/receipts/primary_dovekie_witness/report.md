# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-76530facdb72eb7ebe19f069e4ab3b60b0369e207e04305a5117143895d5da55`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `4041ee80a4969c0ba4cbce831cc6012e33eef5a4a2002428b7249b42e903c221`
- Inputs SHA-256: `f6ec01540c8b2e24491fc3d2273fe2dec8e9a98cdd407c7eee279561d4e63c7b`
- Body SHA-256: `50c0f7ecc73b262a681d01614bef680388021a9647409a25915437543ab41c2a`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=4, candidate_assumptions=19, price=24
- Also: `uncovered`, `vacuous`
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
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=92, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1346540086390353/72057594037927936, 2693080172780943/144115188075855872] (~[0.018687, 0.018687]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
