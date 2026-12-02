# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-fb926e56629b6b9ff82d50ae7c36787f634ca0b39fa8443c6816765b8a2f76f8`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `d4a64f4fedd654051596bd8ceb50a2a56d4d585e1bb0b48c76625cbd9c8cfe7c`
- Inputs SHA-256: `27b9804e2b5174b5f0025a99f6c3d5e650b923fd28954fe685b90bb5644aea06`
- Body SHA-256: `bf38da682ceeb86d5ea4c018740b205aa8b15d32f4461aa679174f629db72711`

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
