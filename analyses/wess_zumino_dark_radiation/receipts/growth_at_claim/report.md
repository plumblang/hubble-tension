# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-73be20763669cde5ecae2dc5327738a5531209c23dce7f9ddaacfd4802c44876`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `fb2e5ec42b4ba1713eb17ec4de3569f8ae73c23a3730bf1bb93db67d463198be`
- Inputs SHA-256: `354b03148ca8cb9e700676b4a4b39ea4aebb23d289e29f1addd7fa551572ce67`
- Body SHA-256: `27b2b75d28a7496719d6ff8a1bbb5d2df52837f58f1f94ded7d4d3406329e9a7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=2, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.022718`, `bc = 0.151518`, `little_h = 0.714`, `log_zt = 4.27`, `n_ir = 0.59`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=9, ontology=2]
