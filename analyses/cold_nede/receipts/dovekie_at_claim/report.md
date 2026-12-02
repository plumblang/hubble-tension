# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-aae085e9a6cc6d5fb91852e6eefa29b8f77f5fb31e1eb4f768a9951bd975ef84`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `b8184847719ca379af64d51ff35077114a13c0ef479aed88812ce035a64eefb8`
- Inputs SHA-256: `5bb7071fda1dd7425ba779d6127c2407d09b7b4482cff723e25aad5d6ce03f83`
- Body SHA-256: `8075448af1b3036fe9678f7a3f89e8938dc4c7963abdb1cd9be0a04bebb10b48`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=20, dropped_assumptions=6, candidate_assumptions=6, price=27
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
