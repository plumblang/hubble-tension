# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-b76a18f067dabb9973127273353e09660131d6b2d77d8d410e4fabd5f8d07dff`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `1a728b08bc57c4e062f769f77b9bc06da09bb8d452c8ba7d1b14980702c38cdf`
- Inputs SHA-256: `527bb119916933db5570a4b83a0a3886334ae0f076fc1b3b59b72a028f0b3232`
- Body SHA-256: `2f06cb46167d36244a48203e41a3ec46aa03377e126f924319a9291eb2506002`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
