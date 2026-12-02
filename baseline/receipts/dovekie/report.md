# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-1ce65107135bfcb2952fa743fa0e0009d40c87bec91811ce4889c66201d13bf2`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `74ed96a0bceca752afc0ead775f72140ee6f26f011847dcc3d6861e8733687e2`
- Inputs SHA-256: `1f4c4cad20d0f5d1a6c3995b610a3b8482fa6e2d67271030340e633a6fbf8efc`
- Body SHA-256: `5f8b9172d4a1669f08306ffb3b846ffb5ac5dfb02d168f1ef44664bc82de5d52`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=2, price=4

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=20, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
