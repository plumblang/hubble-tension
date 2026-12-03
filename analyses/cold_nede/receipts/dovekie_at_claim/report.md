# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-89c7682f9dfef1a50d4a110ccae3dcf1aed7390263a383716ca026dd8614ca05`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `d13054d4991c37956f664c0c8fa84d766c83656c96aca64ee29c92dea2b69ddf`
- Inputs SHA-256: `54c1387741f37453c302cf1df38b7ce5252285d130cceac1116d8ac15a5770d6`
- Body SHA-256: `a7ef91eb20d84348995549333f92a319ff32251b49be12a73c652eec3eddc8ba`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=20, dropped_assumptions=6, candidate_assumptions=6, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548176600891709/281474976710656, 3774088300446805/140737488355328] (~[26.81651, 26.81651]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
