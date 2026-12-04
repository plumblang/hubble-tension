# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-cbffba29e31d90957fc39c5560ac0bfddac21c5ec2c1fbbaa6bc52668985696c`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5e14df81863241f9a26eb06bb5ea5ac578a4f7dd44e61aa89ff26e60cf70ec2d`
- Inputs SHA-256: `5e49d54be6c23ec6fdb55a0ea0d80a259d97a0002a83de86dbceb912825ec803`
- Body SHA-256: `0f4c7377181335f8c945802624c785513162547c907a0d65f465be5831bfb41c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=4, price=22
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
