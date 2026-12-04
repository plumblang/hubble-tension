# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-10134f89e620fc500743dd0340d43de09436ee3d9e1961fd52b0dabf7c875507`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `d93249f538e78d2a41c82a29ce7d1990ea86096aa9c15468324043cf17f32b87`
- Inputs SHA-256: `8802bcfe29808a7cfa2aada58f4ac81b08f2cd53c90e2c8dfbf9687ea3d51fa2`
- Body SHA-256: `a52ada4d6923aa5b7aba6a09cf2e4af4e2e840355c491a87e73dab3d4726ac64`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02270`, `cdm = 0.1216`, `clumping = 0.61`, `little_h = 0.7103`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
