# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-0f0732bab822a4623ae493e94333ecd9bff4b0a777817276219bbb7e4f489275`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `5c0bf82ad7d801e2419934c67f4d2042861d4424f12fb13fbe63b58145c4637d`
- Inputs SHA-256: `7f302f9dfdb01807d5c665a6004ba0e415b72600704358985e0b2d89abe6368e`
- Body SHA-256: `1df8c2ca601cb50b0271dd1228ded57d0a3897979157445f3aa014c91bbaaaf1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=3, candidate_assumptions=1, price=14
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
