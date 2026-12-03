# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-0cbaec3802e288e5812abf727988e67d9c16c53a8b935f7c669df0c7f19937c1`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `86de37fa52984551096d15143f0b13040dc436b331a2b383ac52679f6fb989c5`
- Inputs SHA-256: `b197f12553d572fc2fb3ad31687165bc65252f0024f0f23b715cbba1ea901162`
- Body SHA-256: `e2d4a1c1316c5c1f8340902153a94a5755fd45a5b2b8ada5d28de08cd8b09549`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=6, candidate_assumptions=5, price=14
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6529559205537521/281474976710656, 1632389801384833/70368744177664] (~[23.197654, 23.197654]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
