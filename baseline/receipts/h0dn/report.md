# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-558c2543c4fa6301c38debaaf68e5f65f504c5aae7bdf8634c4763f3deeeb462`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `0417e7d0ace0af6857845f5971f34cb79a4e824ecf295d7634daf91842b722ce`
- Inputs SHA-256: `a6bfcf958205dac10bb5d3949e4487295e28a555189dec24cd0d989889c5bb44`
- Body SHA-256: `5df28238f99d2d69081469de93aa9281c274b3eba9431d4b764106c725847364`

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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2=31559520470409281040324506574983413177605220603458625922256706674852371991660039/655916841683280156681209354199305563258234240005492931821568000000000000000000000 dimensionless (~0.048115))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.h0dn::global_joint CONFLICT(CertifiedEnclosure): the affine budget projections in [h0dn_v00_h0_mb,planck_pr4_camspec_compressed] force h0dn_v00_h0_mb above its budget  [assumptions=36, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local COMPARED(chi2.hi=10755345824577750481564880509741189510868186791555/153745743992709786577396415195543117853121992196096 dimensionless (~0.069955))  [assumptions=13, ontology=0]
