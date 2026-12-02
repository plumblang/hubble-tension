# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-3c719f4922880a53b571fdb31e848575cf928edc2635f4b5394a109182ab613e`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5df0ee8ceb7ec8107c3dd39dd59106005aa9dae3c26056817664a82b38462080`
- Inputs SHA-256: `3407a1da5096a2b15e2b8bc5dc415f2aad4573efba6637d39deb0bd47bf87daa`
- Body SHA-256: `4a01f912eaba992a1d55599b3fc46158c7ad85df65da60cbf7b371824d2072a1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=0, candidate_assumptions=14, price=20
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `compared` | 4 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=424917415480538293102744810158033597821/42535295865117307932921825928971026432 dimensionless (~9.98976))  [assumptions=20, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[3035191426462005/140737488355328, 6070382852925649/281474976710656] (~[21.566332, 21.566332]))  [assumptions=15, ontology=2]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[145526791161399512881/4611686018427387904, 291053582322852732515/9223372036854775808] (~[31.556093, 31.556093]))  [assumptions=37, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb COMPARED(chi2=429401284/52195879674375 dimensionless (~8.2267e-6))  [assumptions=19, ontology=2]
