# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-35e5716ca11295af13053789c37a61205bb248738024df03fffb6faccd8f97a2`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `9cb4e07c8dc568c54e6dc2cfe9380357e81f39bcd12cd4fd3827a627f5e37802`
- Inputs SHA-256: `853b2adc6ae7db875d78cb5c5ef6844efc291d12b9ed0d6c75f9c8af11f815e7`
- Body SHA-256: `49359f8a1c6555c461082f758986022cf80cccd95900330d84b95a661f578c4a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=1, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, b, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
