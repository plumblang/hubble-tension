# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-1eaa007d4e46e9463f262a2e089f14f89b871c7dfa34404167cb5bf6c18e4c50`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `3c66ffd38b4cf7a6adfb99eb7c7a5b9bb71cfa02776b9166d4e8ee5785de269d`
- Inputs SHA-256: `82e8d3c68c5223438108db6080b82275cf18044028886ef96fea5c9b586b043e`
- Body SHA-256: `27c8f40b19d8c11d3964707bde401fb02375d79fc6d938da10b2565c82d9de07`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=31, dropped_assumptions=3, candidate_assumptions=1, price=35
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
