# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-811a983281bf0714fe166e5f203fc21e973c609b47c648c3f2ee966ad73dc362`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `42d9fe9bfe253710cd18e20394099ca761c81cf6ac3e869fddefba3cc64160cc`
- Inputs SHA-256: `f10d1b564bc218671a8a6b87628f762d54ff5a8f5d5c475164fc12a912ed7c87`
- Body SHA-256: `af9892eaa941b100f13dd6d349961e1e7b59878e2aafd9dbcadebd6e6dc13ab0`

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
