# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-f5102dc3c02ad0682ad52766f5c2f993d926ca7cd94f7ef76f38a3e56e41d443`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `69f62b6f3f26259777bd8889843d70311d3c5730d2dea7c60bbf5eb3d58ffef6`
- Inputs SHA-256: `210f2c8ba773756dbd2e8181b744e70783027bb6831bcad2b33aa765b05f12c1`
- Body SHA-256: `617ce2f61b64d0f2d5bc94624aed3908c7bde92198833adc7fee12245dc2ab0c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
