# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-364f69c56a4bf6d474d8c0e742680b864fe49b0392ab672b4734eabfbf5d1c55`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `23007c3bafe6764354be8e633d51d44841e8e2511c79cbfffb1a53b1989087e4`
- Inputs SHA-256: `0aa2c82777d2186858e46fe2d4e9aeaa44014de023bb09d1ffa9e668e55e8d41`
- Body SHA-256: `36809cadf34053db5772a81d9bebdeb6b9d8876fa7071f907675440d653c214b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=5, price=20
- Also: `vacuous`, `unresolved`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `unresolved` | 1 |

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 64, limit 64)  [assumptions=11, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=17, ontology=1]
