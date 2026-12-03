# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-dc9dd14d9a583bb05957078ec7ebf2feb840baf490492745ba2a0bfb9eac90a1`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `0da141c0dda66d76899144d49d0f647b30694613b1b07be3758683c85a7148d3`
- Inputs SHA-256: `2e7fada129b2e051257fea3df08265d2ccd612fc99c7b8c08ab29b221155a74e`
- Body SHA-256: `77a87fd9fca7e7807c21c29964639a2905e1fe46e22053edd0313f345a08cf8c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=197, dropped_assumptions=3, candidate_assumptions=6, price=202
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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=8, ontology=2]
