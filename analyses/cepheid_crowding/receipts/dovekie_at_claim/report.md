# Plumb Receipt: `analyses/cepheid_crowding/candidate.plumb`

- Attempt: `attempt-7b2c3f3ba125957d370fece1460936210ff99bbbcedc6615261b8bd66f024640`
- Target: `analyses/cepheid_crowding/candidate.plumb`
- IR SHA-256: `a1e093b3c3de38f25ad048953a4789eb5939cafcb790517a99debb353ab8797a`
- Inputs SHA-256: `2a29b69704d236e9cbfbd9c96f731829773f4d0e01e5fde5ef8b9f60f8be4f94`
- Body SHA-256: `dad41846ffe3b4f0b6ef100e4752fd362dd5f09f8b8c38293cb4602e3443be21`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=3, dropped_assumptions=1, candidate_assumptions=5, price=7
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0
- Fixed Parameters: `fraction = 1`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=24, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=0]
