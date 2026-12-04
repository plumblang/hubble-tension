# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-92eef84b974e61241a02ac241d78c7a6a44bc1ba6e12bdb306647f053ed51dcf`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `efc0ead0f25b12568bfd95886c20a6020bf15e1663743420b03f2e52e203980e`
- Inputs SHA-256: `76c497a0463820a93e13685b624477e56872f6bff05d0ed497177c3fad4f99d6`
- Body SHA-256: `678ea649fd611bbdc28e0e2d46ee70f139633390b1d2c1769edca2896ef2515a`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=84337701718530201289774678459935403123/170141183460469231731687303715884105728 dimensionless (~0.495692))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=212458707740269146551371903940302981959/21267647932558653966460912964485513216 dimensionless (~9.98976))  [assumptions=21, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=4737397614280319109706067035299301240712294357/713623846352979940529142984724747568191373312 dimensionless (~6.638508))  [assumptions=16, ontology=2]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=13321472190384640163691497113609871685354833599561/36940179500808493768231963383265554446276625876900 dimensionless (~0.360623))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::early   BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=15, ontology=3]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_calibrator_mb,pantheon_plus_disjoint_sn] force pantheon_plus_disjoint_sn above its budget  [assumptions=94, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=25569323947340067129852276901419211277863810129/103118645798005601406461161292726023603653443584 dimensionless (~0.24796))  [assumptions=14, ontology=2]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[1346540086390353/72057594037927936, 2693080172780943/144115188075855872] (~[0.018687, 0.018687]))  [assumptions=20, ontology=2]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[529582465524697/17592186044416, 8473319448397039/281474976710656] (~[30.103278, 30.103278]))  [assumptions=15, ontology=2]
