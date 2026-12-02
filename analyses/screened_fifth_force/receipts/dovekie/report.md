# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-b454ef010fa71abcb974b5a28e6f5a93730fd51364531f56479fb2a954ab90e3`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `2aba5002495d653f4d3d91f2d6ea129d980b64c8cf879536c6eea12b82782377`
- Inputs SHA-256: `d3f79bb2a05d81fb47b565346c6b3637f689fb9989daf6788e0fadae60dcd8fe`
- Body SHA-256: `bfba89284bb63b4d614b1298018390d9f7a668146f253ea765b3bd63a82bc4a2`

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
