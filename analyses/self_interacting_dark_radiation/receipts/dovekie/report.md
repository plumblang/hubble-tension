# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-f530ae5becc01ed7534aa201b410eec202e3c59d6d59bcb96c8f0761b625ed94`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `733992ed6de12422d92924c4f46838c4cdcd4d2c6d5f60eba20aa610be116c9d`
- Inputs SHA-256: `b3a3d320b51465cf6c7b1d91416aabb9b21c523169f9de28688b3e6a146160c2`
- Body SHA-256: `49d25749ca3f9706262887550360384eb0368910dd7075a54171906225cc95d0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=8, dropped_assumptions=6, candidate_assumptions=15, price=18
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
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6541514019168811/281474976710656, 1635378504792655/70368744177664] (~[23.240126, 23.240126]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
