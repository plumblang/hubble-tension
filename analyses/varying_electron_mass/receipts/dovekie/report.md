# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-07fb08d61bc999d73130fe3849d2aa97bc07e2745a53740a21e5c3f401408708`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `8c5d5488f1668f8f68195c4132dc56249cb5e7cec355031c9a2b1ec1182048f5`
- Inputs SHA-256: `e902f09b1ddd4475a83fced2a81c62ecd78617896889e22b057463c174e64473`
- Body SHA-256: `708706660141a13b6373f081bdbed2e658dd7b064648b3f747a0078b82fb2a5c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=19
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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6542332078357881/281474976710656, 6542332078359693/281474976710656] (~[23.243033, 23.243033]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
