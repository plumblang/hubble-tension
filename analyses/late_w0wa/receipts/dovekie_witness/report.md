# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-dd261edd9aa4ee4a2f57f2a0520c88f8be456c904c33ad9dd47059636978b753`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `2c28ab1e4388c3af36f548e8ce23271784ba7717debdf409f75acbbe494aca8a`
- Inputs SHA-256: `98acb531e983292feb305074831535dc12f5364922b78c5c802674fc17455db1`
- Body SHA-256: `4937e34abcaca0dc43980f31ca7ede6ef67064043ef2b098e55241f8045de7e1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=15, price=21
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=20, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[3035191426462005/140737488355328, 6070382852925649/281474976710656] (~[21.566332, 21.566332]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[145526791161399512881/4611686018427387904, 291053582322852732515/9223372036854775808] (~[31.556093, 31.556093]))  [assumptions=37, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=21, ontology=2]
