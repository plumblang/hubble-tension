# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-7b312f585b16b396138deb216b61503bf4dbf50898d065189b1c255980c07e59`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `12f6611c94ec162acced0881dcc982b0a6274b4ab1fd1b6e46d025bd9e7e48e4`
- Inputs SHA-256: `6cffb48bcfc625cc0bf8e56d2c0113002e5c516f98ef5f682ac03651f294db76`
- Body SHA-256: `e1bc901ecbe2ba8c39590243cf4512239a7e8149494c41c88e861df6be7c4a84`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
