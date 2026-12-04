# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5321df99f3ee67bd57f57504ffe2dff5ff5e933da7e902a89d1842ae45229675`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `0d0db44ee24f7593c7e281a6f08da36cad0420ea776462de8ffc0271c0257f5a`
- Inputs SHA-256: `5578b2201fa08953b78abb470dd9d27730c826275ac75525b9f817c5f9ddfada`
- Body SHA-256: `038264067c5a1f572787ab0181050d1cbac6ecae02ee3d3efcf6bacf4e7fc714`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
