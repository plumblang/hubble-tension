# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-2c472eb4184c0b9dfc280fc34176867bc675903e7b81f2271003b60a30f2c23b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `571365525d1b336ff741faee2aebadaf359f6cc8168c4d06c01a7444e391b586`
- Inputs SHA-256: `36440f3ac3be8a0fbe674fafc61444e470c701ec6c58d2810269309fa1cad8f1`
- Body SHA-256: `1deb616a8261241e288588514dd21c66870fd6735a4ccd64dddde59e244673a3`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
