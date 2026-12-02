# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-b85ed28a6989a98209dc8d0900c43237051e89423d9df8ea902045b2ca29d821`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `1c337a6dffee2bda938db394a296451ff3aaaa0d56381bd9741bafbba1570e50`
- Inputs SHA-256: `4d9a9ea4d03f5d4975b2770abfc05bff3b74daea6c8116e31490c05bd638a6a5`
- Body SHA-256: `70145a08832db400408baf9ec5cff6dd835faa64bad8e2de493854d9db7fc1d1`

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
