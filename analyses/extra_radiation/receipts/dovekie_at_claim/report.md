# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-1d69bf53208638659e67a0a742ffe150049bdef3dcabbcf2b746fc2e59f7f45f`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `9b15339fb269af6f6ac941cb267e3e29d5f0be393114b00a191329bfaaf2cd8e`
- Inputs SHA-256: `7a741539efdd6f2fd549451455256684536ffda395c0a12738e9dc9aac39d375`
- Body SHA-256: `9a7d64d4c2a9d672fa1e81fdca1753abdec4b70d56f2c81ce36ba2f56146d454`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=9, dropped_assumptions=6, candidate_assumptions=5, price=16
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[7159624348091665/281474976710656, 7159624348093517/281474976710656] (~[25.436095, 25.436095]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
