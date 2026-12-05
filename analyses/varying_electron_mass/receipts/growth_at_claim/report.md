# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-47e5e863acfd70d818462f2e28e8b85b1f05175069b80b2e2a04a1f68bec8180`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `12f83b6ebec5b44fa22e2a4421198cf1412c04788a8f143b15c7608e0db5aeb5`
- Inputs SHA-256: `77e45b08030910081989af9cf26f6d146ec98195e9f081dfb5456b16303b8e00`
- Body SHA-256: `7e2c529d0b35c4b044e2cae59618ac9271d2df0832005ae3326b3190e0dfc81b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=13, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02269756303`, `cdm = 0.1199036898`, `little_h = 0.6949951035`, `mass_ratio = 1.007901667`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
