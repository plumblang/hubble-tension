# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-273b68cb3306adc024561b2b8f138c48e7ef538d52a3f4a21c662d4a1960bae4`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `b9e6bf6007ee4b1f353a62a7a8f90e83a19c00359f04d77c2b06cad381b9910d`
- Inputs SHA-256: `ee3e29cf906cd0f1e55e3de4194d1f556db823cef20c890bdf93ed8aa2689306`
- Body SHA-256: `ddfdf83062d7a54c81f497972fc33f1245d4d72796690a74ca0b3a47b211d4c7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=5, price=6

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=20, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2.hi=1098099761550968406891333346893961539556884765625/888066873955841389884404911964716260400123871232 dimensionless (~1.236506))  [assumptions=10, ontology=0]
