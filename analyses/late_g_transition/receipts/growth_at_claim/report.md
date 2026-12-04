# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-f8ead8fc5e794bf6397f520b26fa96491598dbd2b9f5400f0532f0d5866a8f6f`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `2916db936c844cb08e6c6fa5fde7f83838490b433b2573a5932517c762fda4de`
- Inputs SHA-256: `2e0e7867f105f63d1313ca7f04b3893767035721228a976f0a3a49eff4ad4dc2`
- Body SHA-256: `a37d5c1427ef0160103137081447910633f322cb2716810ce4f4b6924c7d9b9c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=2, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
