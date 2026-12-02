# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-60b6214d39a26c149723fa6a750e05611a401cf6604c19d4cf3819bd1f8af1eb`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `85951057dd492e2c9fac0fa0d68301f2db91e18baa49bf0a7b7b3057f28ac56a`
- Inputs SHA-256: `6421713483a8e5ca9aeca92dbe3ae69cb0fb0bd5002453e1f4d30c0b14504448`
- Body SHA-256: `f3f6161068ff747785a0cfc811fb4ba3e5dd077967bafe51e606521298c7e932`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=17, dropped_assumptions=1, candidate_assumptions=15, price=21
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
