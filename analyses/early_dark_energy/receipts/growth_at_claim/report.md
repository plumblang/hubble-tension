# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-fec4133f86b7c12c535fa851a0f223caa3d3ac61a39c6d9c24630afe53b097a7`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `042f2466f2e538f1c8cb4367cd3c84b9a6ebeed98bebfeea3d0051db0f395c5c`
- Inputs SHA-256: `e49869f18583fd0a039c7428e942116ea32a00fc77d50a0f134e4c4e2c0646c7`
- Body SHA-256: `a8fc6f2a8fbc3bc05c511882f9f1ceb24817826511bcec72c2535e3b784b9370`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=9, ontology=1]
