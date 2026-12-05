# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-025548b9a59cb53420b8348b1c52f3f9c6efabb2c87ef4e258fdc35823952a15`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `e8481490bacfc99262e153d9b5279c3d5a092b34fa8a0a7e5bad0eb8d22ad6d0`
- Inputs SHA-256: `2127dfd28d41f831286f17e30f9c49cc6b181238ce24a823577b5150814871ff`
- Body SHA-256: `e29ef580e4c63422df6c96ef51e0eb812a486e5281eb877042d78f7df5d8e661`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=13, price=13
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
