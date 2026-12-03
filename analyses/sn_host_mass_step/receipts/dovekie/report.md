# Plumb Receipt: `analyses/sn_host_mass_step/candidate.plumb`

- Attempt: `attempt-e8820841d0a3c1962035b3274c4e29c0c6b39762603efdb730d74adf6818d794`
- Target: `analyses/sn_host_mass_step/candidate.plumb`
- IR SHA-256: `03a509f02f53298e2717c5e6eb29b3592ef17b918aee67a507730164afca028a`
- Inputs SHA-256: `dd4db6788c6ada3abaa656be1f2ab170018ad0edc652ef96f5d130f19ae63b95`
- Body SHA-256: `77c735aaa35f8adb25a290abadabe9bc64693966d0d20c45f1b0e7b296458cc8`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=32346764336771207539406928108090300069/1329227995784915872903807060280344576 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=10, ontology=0]
