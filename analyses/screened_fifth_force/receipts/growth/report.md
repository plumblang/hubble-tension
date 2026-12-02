# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-a7770f8a5ecd927d65a7e4925a6af73a6a193ba3f743d58f93b5c667a2eefaa7`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `71e81c0eb4eb43e21fed51aa1493bb7c8c2bb1b99cef1ca9eb8daf8be17b7500`
- Inputs SHA-256: `134495a229f802df7ab77900a7b75cf4e01db4b77f9d1973adbca12870772262`
- Body SHA-256: `7c63e22cf7431445b76b25accaffaf2e05b448b44db8284a2e318771f5567d48`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=6, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=15
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h, x
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
