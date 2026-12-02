# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-30db293743c9b6784c42c512962694b5719a773af8a810960083697d5cb8fa01`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `e5e4b7b8aefaa826c2d1ec58d73a918a13acbac3b12a913f9b96f657031d5f4c`
- Inputs SHA-256: `bee936ea55599d5d20ace6be39d9b20a61713b1eb00b52c7aaf61af8efe83774`
- Body SHA-256: `b2850538561b019185b6a8408b683a4751071e15a607333a9758a764d0ebd694`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=5, price=7

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=20, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2.hi=605336608244729072411491289327943052777099609375/113672559866347697905203828731483681331215855517696 dimensionless (~0.005325))  [assumptions=10, ontology=0]
