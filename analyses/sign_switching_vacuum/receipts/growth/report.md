# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-375f810884f2dbc59b6d8af4b9831948fc855d1defb5ea70596818e90a035465`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `a16b135aa59c5d140e5e3d0e7ef968bd182b19a4b8cc774f7db46d2ceac98cc6`
- Inputs SHA-256: `0f5f7dc3d3daba79b5535244f9e9845160e6215e5d177492e2ad58b98d798fad`
- Body SHA-256: `502bfac32472fa5082281d2627c4ac80946374461e526488eaf8f5f5393d7977`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=98, dropped_assumptions=3, candidate_assumptions=11, price=108
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
