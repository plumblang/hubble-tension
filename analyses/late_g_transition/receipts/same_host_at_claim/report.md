# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-3e139b0f6821fe3fefb080ad9f0479dbc17e2dd5277032012ea7a613c3527318`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `e0668fe311376e3e00f2b1cfbf636d8ee4c089d804ee5d12bfd1580abc7b302f`
- Inputs SHA-256: `4986a116982bb7c413602b4e66b77ef77093dcf4d67ca9179503d1a650d8e90b`
- Body SHA-256: `8786cb9355b3d0a89bd0f8cd60890e1c289485acd08535dec8f5ad5ee35f6843`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=0, candidate_assumptions=4, price=6
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: calibration.n4258_only
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

## Findings

  - std.cosmology.same_host::paired_hosts BLOCKED(IncompatibleConditioning): `cchp_r24_ceph_minus_trgb` is conditioned on `matched_host_reduction` requiring `calibration.n4258_only`, which the model does not grant  [assumptions=11, ontology=1]
