# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-a97230075fe171d062046c3c1152c5efe925cefa537d044291a49c513235ec9c`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `69f4f2ac5b9494e72338a249eaec3aaff9ae5cbc12b0b2b3e1819575014304a8`
- Inputs SHA-256: `832a8361838f31df6d380aff3ca731703e6e60b8fb0f510031e3e8135ea4086f`
- Body SHA-256: `2597fb4e6e91d91961ed5e5d1b896d7a343939305d85599ffddb39d874940ea4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02259426168`, `cdm = 0.1181630366`, `fluid_neff = 0.02281103436`, `little_h = 0.6843579270`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
