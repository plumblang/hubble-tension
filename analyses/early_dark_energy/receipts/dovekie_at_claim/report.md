# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-3818badc1c31a1f5dc494307fbd2340b87c11e7c87d888325c5e5837c4795fdd`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `efc60d3d6fa443cf12902ed1a908d176dbf5ca0360c24ada0c80a58b9915471c`
- Inputs SHA-256: `e36a3ee716b56b1ca9ffd270798d7bcacfc6d1e5b44a505a175164ed6b970d62`
- Body SHA-256: `56ba9428ce177aca3d02b963b7d02001e602192ec5db6f8efc2f65931acb74e2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=10, dropped_assumptions=6, candidate_assumptions=13, price=20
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
  - std.cosmology.expansion.dovekie::dovekie_sn UNRESOLVED(BoundTooLoose): consistency search reached max_validated_boxes (progress 67, limit 64)  [assumptions=11, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=17, ontology=1]
