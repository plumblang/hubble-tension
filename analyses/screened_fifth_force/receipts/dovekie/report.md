# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-69b2aa051446a2e2fd223896419d7b51994855a1896a8ded53c0da64b9af475f`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `80458886e8bd22845e86dbff982a2da338a490add5c121c8d9bba4c94cec8f76`
- Inputs SHA-256: `3abb21e54098bf2511af6d6d72a02de114cfd89bf0cf8b8b659e40ba7e05d86b`
- Body SHA-256: `e4ce5da1f4aead43b440f0aa4d4c564175aaf0cba8ca33381d21c009c26159c3`

## Audit Summary

- Status: `not_contradicted`
- Next Action: `hold_for_promotion`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=0, candidate_assumptions=5, price=8

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.hubble_companion_dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.hubble_companion_dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.hubble_companion_dovekie::global_joint COMPARED(chi2=[174492216940070448685/4611686018427387904, 348984433880201485403/9223372036854775808] (~[37.836968, 37.836968]))  [assumptions=32, ontology=2]
  - std.cosmology.hubble_companion_dovekie::shoes_mb COMPARED(chi2.hi=1957781775032722693069113322713595971099853515625/3552267495823365559537619647858865041600495484928 dimensionless (~0.551136))  [assumptions=10, ontology=1]
