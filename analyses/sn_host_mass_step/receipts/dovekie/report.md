# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-1441c59c8fe1743094be912ab7cf0bc08ad7fdf06bceade0b2f78fc6de9cc5e1`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `2e797a4b1afc93d3c6c808c45ba57a8a47e87d22ccb4405ca6e1af763447b4c1`
- Inputs SHA-256: `cadd7a526f1877feff2b7e0cda9055a7b8a5a8040bed2563920895eec08a5866`
- Body SHA-256: `65753c43b26f37552d6de64bb5a739c760feab07ca338a873e6f14a11384ee54`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=4, candidate_assumptions=8, price=8
- Unsatisfied Conditioning: calibration.shoes_2022_baseline

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=0]
