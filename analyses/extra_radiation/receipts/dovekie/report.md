# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-e8b28c3a638048a41cef2d094e97cc16d11a57e0889f9afb2593fd581b1b95c9`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e24d351b2b469ed1f3172a23eb4657fd5334a2967acc9edc30ad4d0b32437336`
- Inputs SHA-256: `821235891e1a0538401abfd65980c7185d7d40a0cb62affd9bcfed941b6c6f5a`
- Body SHA-256: `416feee26e0baf550c01c719606a33f022536c5d678dd8c1c378733bd2b84855`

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

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6529559205537521/281474976710656, 1632389801384833/70368744177664] (~[23.197654, 23.197654]))  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
