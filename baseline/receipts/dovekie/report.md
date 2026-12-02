# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-d5fa049f4cd8c3e9713b13b6dacc57fdde50da192866ae19ba499689b7da8dfe`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `55f980a67ee99661d92f84f60b50bf1eefe244673302266173b8d66710a2fc88`
- Inputs SHA-256: `6cf49ee0928a5a3902883e09a082108b45797ef071d4ad34d2fe8c39ba358ac2`
- Body SHA-256: `d1b2617b4186cf075f37e2969546b197008498e060f39805a8a73f7a74a7c73e`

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
