# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-f51917f8bdf2d4c4b711b6ddfc6b58502f809112a9ebd409420c3d7bd7784eb2`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `266bd68b4df1fee09a24a39e13df53c40f45c4fa34f557ed3976d15787edfe94`
- Inputs SHA-256: `66b36f7080e87ec7d1e8fdb25118561c63f71468f60e74fb570d2fcb4eab0d5b`
- Body SHA-256: `9de78f6ca03cb55cf15629eb8583a228af3b76f25df9e45342cb6303c2a61312`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=12, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=20, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=0]
