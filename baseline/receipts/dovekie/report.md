# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-da3e05c2caaf18153860284f47541645385b827fca37bf03bd7ffb2cbdaab969`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `2205892a6890ddbbd24f16ba9e41b99f7f28e320df49a3f50675c3edde8bce53`
- Inputs SHA-256: `2abf8ccd0273629f61953d2177ea727b82d2c8d9476d8c8ec837084d213c82e3`
- Body SHA-256: `50fd917d6dc013b1626715ca33233046e75f393cca5f566862218c8b33fb63e4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=8, price=4
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=0]
