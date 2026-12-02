# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-18b0755604398c16f3fbf4361d3a21f575f001e0664994e586ecf2768fb2a913`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f86111e331b3e8cdf62d655b5e5d3c372bb1c3900d43838bbfc89e83eb7fff2a`
- Inputs SHA-256: `3d626fe666947101c30fb921b02e5cc479e3ff5531da3d42fabcf86b2e6d751b`
- Body SHA-256: `1327d7ff6265ec63f2e62602b79d5e77132a37957d074d70915b6c3045a34ca2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
