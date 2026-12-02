# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-d1311723bfe2d5e80a0a3d4fd6ed301c566ef42bcf4293fb84bbe9bd19ee9073`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `e3d2fb800da679bbd502cfc353db50e678040a885f6cb1faf94b9c427353dab3`
- Inputs SHA-256: `2d611433c89f10042bd1f1689691710896403e13983a4d693303f357819eb4c7`
- Body SHA-256: `1a382dcb12d6554cd9e69ab7931742ffdf69fe4447ac8a779aa97b29c0dc3db9`

## Audit Summary

- Status: `unresolved`
- Next Action: `supply_witness`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=4, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 9 |
| `compared` | 8 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion::age     COMPARED(chi2.hi=207561033555500104003654487714282154735/170141183460469231731687303715884105728 dimensionless (~1.219934))  [assumptions=8, ontology=1]
  - std.cosmology.expansion::bao     COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::clocks  COMPARED(chi2.hi=2256527180071238748721494321138408837088011/348449143727040986586495598010130648530944 dimensionless (~6.475915))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::deuterium COMPARED(chi2.hi=326840836101631903285989896379625656910705059779281/329382357030488398802011053890592230356333908456900 dimensionless (~0.992284))  [assumptions=7, ontology=2]
  - std.cosmology.expansion::early   COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=13, ontology=2]
  - std.cosmology.expansion::global_joint UNRESOLVED(BoundTooLoose): validated enclosures straddle a block budget after 64 boxes (search limit 64)  [assumptions=55, ontology=3]
  - std.cosmology.expansion::helium  COMPARED(chi2.hi=633055868094488899750261273472032780665605137588441/2639837332428943396005405729093786204253528155750400 dimensionless (~0.239809))  [assumptions=6, ontology=1]
  - std.cosmology.expansion::ladder  COMPARED(chi2=[8636137871882837/18014398509481984, 8636137871883645/18014398509481984] (~[0.479402, 0.479402]))  [assumptions=11, ontology=1]
  - std.cosmology.expansion::sn_shape COMPARED(chi2=[4472212103002195/140737488355328, 4472212103003095/140737488355328] (~[31.776978, 31.776978]))  [assumptions=7, ontology=1]
