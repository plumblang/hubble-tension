# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-1f3d2d7b5cd02d992eb8881734af492f0c5a86f453deff3ff12e782e70850742`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `2505b16c933995b03de30356ecdc631bc58ded444417539f2938e72f66aab851`
- Inputs SHA-256: `140da30a82d63f69ebef66c81a010d8553b2191ed040273bc4b5a3b8978f6369`
- Body SHA-256: `1656b447f655eba85cc5cf882b5a9356d33a61bc6a7bccb14f7794c3309ed631`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=5, dropped_assumptions=6, candidate_assumptions=5, price=14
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
