# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-5f56e4a1afda8cee7609dcd90bcffe76da267b81ba8c56e4a8ff795aa5626871`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `e5586d166ebc1446d80fcc1dad74b5d33876c5520fdf1194b2226f0c18676f87`
- Inputs SHA-256: `60c6a987199ba5f7e37f549579bcad97276b33c94db6ee123496432832c57234`
- Body SHA-256: `ca269b1090c61f48d4ea16f4fca2f7ff42e2ffb2bcc23b32c700ec94bd12b3d8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=2, candidate_assumptions=2, price=7
- Unsatisfied Conditioning: calibration.pantheon_cepheid_distances

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `blocked` | 1 |
| `compared` | 8 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=7, ontology=0]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=5, ontology=0]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion::global_joint COMPARED(chi2=[545984301532120454367/9223372036854775808, 556055061029768459363/9223372036854775808] (~[59.195737, 60.287611]))  [assumptions=43, ontology=2]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=5, ontology=0]
  - std.cosmology.expansion::ladder  BLOCKED(IncompatibleConditioning): `pantheon_plus_calibrator_mb` is conditioned on `pantheon_cepheid_calibration` requiring `calibration.pantheon_cepheid_distances`, which the model does not grant  [assumptions=10, ontology=0]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=6, ontology=0]
