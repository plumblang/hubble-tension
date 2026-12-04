# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-490dba0254f2f0e8cc95b9f9ff94c8eeba644c3021cd3801a3caf457a6bedc32`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `b580fbc2ac3de6b927d2c6a0a4ed9ca0cc6576c28dc6b266e66e74eda7fd0f70`
- Inputs SHA-256: `2603ba1d2c2c33f6bdb1438b2ef51e0deccae98f104e75dc2c7cdabd6ae69c09`
- Body SHA-256: `bc7b778e23945640fd18f53ee8c2e7028e78457eb39a4a4f4137252a19ab499a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=7, price=32
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=17, ontology=2]
