# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-b15d46a45334a72e8452699d51f60a6b5e567a1c97fd87112cd766a43328a627`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `ec15c56142bcfa0c77713860dbe96cf2ba3d0449762b0937baab7976a70990c3`
- Inputs SHA-256: `4b5f43ffeb6ac408b2d2dd4dd2ea26d610e8b5b863e95b9b4dcf83880d539acc`
- Body SHA-256: `ae5c69dfeb9ab0b70b71855539680c8d5f2b50157f02a9eb4f92eea8bbce5ea9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=11, dropped_assumptions=9, candidate_assumptions=5, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: clumping, delay
- Unsatisfied Conditioning: calibration.shoes_2022_baseline, ontology.cold_dark_matter

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[1655006685627591/70368744177664, 3310013371256083/140737488355328] (~[23.51906, 23.51906]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
