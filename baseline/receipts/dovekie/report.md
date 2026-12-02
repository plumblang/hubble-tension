# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-81d2896baa192e964a4e46c260fa12a4e4de4ddb6e07f132c8e5934b2330ebdf`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `1ffb51f715e324e4c5e2bb8a1b1c2001d817c981a91fbd98a8b7e1335cf12d81`
- Inputs SHA-256: `661cf416dcc54fd6cec3e7046c263f2f1460086b2c9d319810c8c247149b6433`
- Body SHA-256: `9c2c6ec2a0710a7e0d294dfaaf3844448160d5f6165d4a2f53508d7d3f60a2be`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=2, price=4

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[692077115159378338439/18446744073709551616, 692077115159499842185/18446744073709551616] (~[37.517576, 37.517576]))  [assumptions=29, ontology=1]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2=0 dimensionless)  [assumptions=8, ontology=0]
