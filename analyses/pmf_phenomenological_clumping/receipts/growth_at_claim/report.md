# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-86bbc06d68338eb4411a417e762f71338878861eb0bba036d4df757e6b86d321`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `9fad88743fbbd09aaa836ca82f149372e005de6dd27790fb81e946b222684efb`
- Inputs SHA-256: `e9756cf3e8dc17fdb79dd1bc1ea235c390b8761ff8054b5d5e5682037a21604b`
- Body SHA-256: `e7e3b16b12611339f914cadf7d5d655fbebee46c076f828a624aef222a5a2744`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=1, price=20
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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
