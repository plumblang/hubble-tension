# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-43bf1605ef89c5d72f6ab5b4905140e0908f0cf9490696232449befd679b3357`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `938d244c21869ebf55d3c52d32a432cf97e603c254c264e5b8a14ce5d1e62b53`
- Inputs SHA-256: `7c17968d2ca168977fa8747ea7977365504344972e86850cb4221c9e639bc6b7`
- Body SHA-256: `f11f2a9e1dd4a51fa7f8eb9f2bac4f5a7ad16410df57f5306fd51384e03e7db4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=2, price=4
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=0]
