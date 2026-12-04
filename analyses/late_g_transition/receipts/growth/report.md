# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-1bf30e79b1ec7d37a0b35ab28fc5df673000120e23cd9fbe14b60c22f46add13`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `046dbe0d436b01ab84daf6f4788d0acc45519eb42c9d63fb5725d5d7399d816b`
- Inputs SHA-256: `77f8c6641fa0337abfb689a2cb5470692dcc177fe36131a61f8f9c48c374c58f`
- Body SHA-256: `8db063c41a613ed584a3d4aebe554f5dbaec6c59fef1e3a87b4f408d6aee33a4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
