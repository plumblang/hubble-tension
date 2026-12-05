# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-60d26b3e919f56a499249f94ca13f31917b772176380256ce0fed123c9d783fa`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `10bc1595829e89abff959df70070611916f11c621f153203a6af4d85647b9862`
- Inputs SHA-256: `133ace86782849618300a223e0d272728e1dbde86f937702f7bac1caa487639f`
- Body SHA-256: `fd9be55d5d9131ae64ffa4e174120ae3c9972bc2632d9ef6397c7fdf019632cf`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=23, price=22
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
