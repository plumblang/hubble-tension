# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-1d3d2d45caf39f83d51d59bc2009e0262d67d3f9fc9337ee2ccc9dd1aec864fb`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `173bfa79a07d9e67525f17b05089ea69d80260c896794cbcbe86b710f2a2e7ff`
- Inputs SHA-256: `d6af9e4aade8d1c9dfee15d06db3377eb6f34e902b364e244444f73157ed2826`
- Body SHA-256: `06c4f240ed63645d0f2a213612e7f91e0cfdf2b2eb73aea698475a7871c53bed`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=12, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
