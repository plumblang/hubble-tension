# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-46fa763bd8188b922a343325dabd500f80e6f15fbe2c0ee7c4390f34725220e5`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `a0aabde06d4d097e144045ac0ce03fdf6025f2f9be68db8a431da5b120fb3862`
- Inputs SHA-256: `6a620b1b0a83be301dcfbdde4a0a4d3b5a8a30a6461123e590d01191a9b0256c`
- Body SHA-256: `b0e8f8725062098c9785ef4b534fd9c053725964b06e3e6762e8c2c8499cf5a2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=5, price=8

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2.hi=1957781775032722693069113322713595971099853515625/3552267495823365559537619647858865041600495484928 dimensionless (~0.551136))  [assumptions=10, ontology=1]
