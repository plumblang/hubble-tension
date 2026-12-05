# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-1b6cb9918f3debf316dfc968658764f40c6dca9ba5305808d7ad10bd3401ca67`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `2f12e9c058ca5cdaeb1f51fcd2190c75130f554e7a314d7d9ec762363b241e9a`
- Inputs SHA-256: `4b246a6fe19b3475fa6db8e8e24c78736ba520b1b52e0aaf9aa68a2775ebf29f`
- Body SHA-256: `db851a2f74aae8bb90036d02b036c68af43a4db598fd2581bf7211a3ad080a9c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=8, price=7
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=24, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=0]
