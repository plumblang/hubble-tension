# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-4b880a5b75799b374f3abf8f318c93d3d340b02c81b2a3628ab5b9fe52e93015`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `57d8bee0e5bc703e4729d104db45d12daf3dcbeff1a7b3b90d2025eac07f2141`
- Inputs SHA-256: `df5dc3c9753ccc99383698c56e896cb9e34f3340615c8b942a2569dd5a8cf2b7`
- Body SHA-256: `9752c0bf89a0cdf223e2c5dcb154d961c09fa3a4f2f1704adb1df1ad8da3dfed`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=8, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
