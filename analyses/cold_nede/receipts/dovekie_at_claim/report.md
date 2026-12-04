# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-a22d339ee9e737b990e1af54ef1b52b6a0798022d5418632fc910bf0415f9c40`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `8af7bc6abe7c50057e2cd349b68b359fac22d8bc95906152650034eeb74bd621`
- Inputs SHA-256: `8b6b5b90c4d7c971f830a22ef4da5303d120ff1cc5002cf5a14e824ab50be938`
- Body SHA-256: `9941afda03ff3138a0d230b225fb575c4e84fd55fe05e9cc9282d817f223c763`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=6, candidate_assumptions=6, price=24
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02296635`, `bc = 0.15353455`, `f_nede = 0.1296225`, `little_h = 0.7146053`, `log_mass = 2.574423`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7548176600891709/281474976710656, 3774088300446805/140737488355328] (~[26.81651, 26.81651]))  [assumptions=11, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=16, ontology=1]
