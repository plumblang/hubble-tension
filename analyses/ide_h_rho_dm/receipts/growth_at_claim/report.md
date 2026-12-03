# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-8671c53163e93fcc8f5101a56a5a6fff39d792c174701574cac1efcf6e71ec06`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `dc2a86c6bb1d01db5bb99c096afa475b5360482d781c219fc1ea2024ee78813b`
- Inputs SHA-256: `8b3f6527c0b125802d7ce120dba104fe3ba9e0e3581798721f8218193eb142b6`
- Body SHA-256: `812d83ab5bb8e795ef88170c2c0ccc4cb4877c4ff9fa48a0d3d6a46661b2b668`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=86, dropped_assumptions=3, candidate_assumptions=2, price=91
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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
