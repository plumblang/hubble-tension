# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-ae2c08293a04000ba9ee8958120e0f3059495fbec57e25aad56bb2c138bd17aa`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `aadee150fdc424a1ac019fb9abdd64b14951c794b3175210de00198e1c7edb6f`
- Inputs SHA-256: `57ca2344f37583d17c5a08208ccbe4ac8fe07f9f33320a92720e267ed560ac78`
- Body SHA-256: `40799696637f4c240d2be0733e98fc8019afe9746b53dad343776de66ec9976a`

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
