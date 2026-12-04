# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-1348804434d0a9536d244bf87c68a8058f29d58f49189f77d4578f6698cc3266`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `b67ccc20a6b4fd292c9c2327a51d2a672c548244ab2f37b4cb4f05728f22d43f`
- Inputs SHA-256: `79229a6c2937d8447c346588cdd52acceb3f838c00421e32651443aa14f5dc4c`
- Body SHA-256: `046b4a5f0f031095bfc9f949dcbfb1e780bff4037c5cc986368c96127d6d9a7d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
