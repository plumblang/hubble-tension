# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-82161024add7e0f7db5f0898536f96738a1ebfb6c92b89b7ce215719679c68f8`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `f43b6c1916324aa2984090f6a46df9240550085251de8eec26a7f28f66429df8`
- Inputs SHA-256: `8ac9b6bab39b79c256e7efe5800e44aecb853d9f5bae6123ca469964434b9044`
- Body SHA-256: `f9797fb5c3dd664ce026c8b19ce0b98eaeff10730ef3ac885799eefddf7bd23c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=14, price=28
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
