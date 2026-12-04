# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-7b595ddddfe93c649834a30dcc07c28781d7cab3b942c53192fb8094ef8b7214`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `378f1a6d64afe90d24518d5700ae0e9e0e1cdabeb58d64f57711220db5a69fa7`
- Inputs SHA-256: `4ae3a547a0272b6b61111ca0e6a715c18c50939d56d25131dcd84be973ae4532`
- Body SHA-256: `cb29e9cd187ed66e7b3fc721cb40b096f879aea1ae00c969bff802cb1a2bde66`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=3, candidate_assumptions=3, price=7
- Unsatisfied Conditioning: calibration.shoes_2022_baseline

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=14, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=22, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=0]
