# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-1710e2f5538b5e7485239fd5ce04f0b7c5bc4f05f42cf1e78736e24c9fd464e2`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `2be7225a635f7909decf95377e0d612ddb815085d46147ef58dd74a3b58baed5`
- Inputs SHA-256: `37ccf9d75e010e174a5664f4883317b2814b8a51cd5645f1b8bbad2de1e62aee`
- Body SHA-256: `0427fa79215bc9c3e32c51b927fe18bcec95d18351397c09ef95b8c9639e2906`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
