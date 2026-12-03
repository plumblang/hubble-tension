# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-1ff6c473aceb5f2a2e8560987f9f29e1e8aece9193655dce7439abf569f1c711`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `74f9b6da61709512502f13bbf6982bce8d106e6e2d12952af9d3a7d4037d6ede`
- Inputs SHA-256: `76daf65eed4090fbd60d4ae1be532f8889060558454d45bcc9bbd3165292fcad`
- Body SHA-256: `a0c81376d98a4e3747272619c8f969f10b6360314e1b36f4a70f4275173d1d6d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
