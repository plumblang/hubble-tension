# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-98cf02fd6d0664cdbe9d12e3235bdde210793c3fe668cbf383aca4e0a9216e4c`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `bd9af3be2ae10b713b456c1b3d7dcb6846ebeef22562c499bc44a908ba92e5c0`
- Inputs SHA-256: `99c28fdc65ee487aae63dbc53ff9db05d5db9a8adf45115f0ae9de43402d6b75`
- Body SHA-256: `25a26ce492e2518d414bf8e7abfa08ad8fe5a0fc1965b851094032c6ce087698`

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
