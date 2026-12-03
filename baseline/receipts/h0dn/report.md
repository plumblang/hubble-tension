# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-53ea3f5d82a7a8055e68037840e72b9b14dd960d7b84b5f67fa5c9184431da77`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `e03c0caa087fc6a0363ba331b2e5638eb53eca5d4fe988dd5c629dac3b3c087b`
- Inputs SHA-256: `726ddc7e2a6fafbaa5971b3e95f1e335ea5b053bfaa3268a4fe3795dd6d1e2d9`
- Body SHA-256: `c3f10d7cba591ef4eb31ff75fdb3942e305201b923a3ed817eb8d424ce8861fe`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=0, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=3, price=3

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 3 |
| `conflict` | 1 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [h0dn_v00_h0_mb,planck_pr4_camspec_compressed] force h0dn_v00_h0_mb above its budget  [assumptions=34, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=10755345824577750481564880509741189510868186791555/153745743992709786577396415195543117853121992196096 dimensionless (~0.069955))  [assumptions=12, ontology=0]
