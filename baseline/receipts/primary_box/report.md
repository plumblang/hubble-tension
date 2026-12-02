# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-3f95bbf36617eddc98a11725326b68be14a348c5bed03f7aee9d23636d713980`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `f2e33959b250758f7d35baf9c8cbc807e4ce51b3d299ebc6377ac1f7195d7813`
- Inputs SHA-256: `ab11eb29ffc2b711f824c6ae6fdacde3c441a050e8ea45b4c47811537e18f3ed`
- Body SHA-256: `f3e8fbdef776117e7550638198092b6fdb7244d141852b202523c29bffe1d1ce`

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

  - std.cosmology.expansion::age     COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=5, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=38521415202539119555075194406897302421390858532088703796546561616167/800679738382910347511241887450324173899211718756705239040000000000000 dimensionless (~0.048111))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [pantheon_plus_disjoint_sn,planck_pr4_camspec_compressed,shoes_2022_mb_marginal] force pantheon_plus_disjoint_sn above its budget  [assumptions=51, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=5, ontology=0]
  - std.cosmology.expansion::ladder  COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
