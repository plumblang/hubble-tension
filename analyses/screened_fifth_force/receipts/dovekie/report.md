# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-484b3c2805447d79bc397c038484d2612ef05ee6558ceab1152c878f24cb81d0`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `fd08ace227d1723fd493f63206e03b10de50118a3e43ce206c72d3bdbb9117b1`
- Inputs SHA-256: `b33c1309014acaf6bb0f094f3a4c30dc74c41876e46715d79c7de922f971cf53`
- Body SHA-256: `8ad4c691543eb6679ffc79b887148feaf0ec98d293e7f6bf2b616b4ccacda957`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=6, dropped_assumptions=1, candidate_assumptions=6, price=9
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=14, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=22, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
