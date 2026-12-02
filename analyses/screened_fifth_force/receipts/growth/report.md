# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-088de0f39c068b9ca5979187e91cefaf4bbb1290bebb9ebf48e434064b2124d1`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `9f11722d5e2cb9cb4a630cb7335b46f445ac436e0102a8cf58aa8acd5ff95e4b`
- Inputs SHA-256: `7cd7fffef6b6d2149aeb981e07d71d135dbc345ed1e6523cf1d4eea15ae69a86`
- Body SHA-256: `5252aaafa2fa2e3b39e4c14b98c22b10dd96555d5e79a3afdd4c29cc996a9ad8`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
