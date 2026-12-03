# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-9f4a234116460054d9ad4b07807beb2b848635e365975e699a5134fa854c77ef`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `7a273b9b91621edaa35c95eab3d806e6138c70a24121aeff7beec867cdbc3532`
- Inputs SHA-256: `279264b1266fc930f29f321b30159117bba09487cd29a2e1bfacff271afc9e52`
- Body SHA-256: `de39446cf28f40c2cd657dd20e4940f22e1f5c0f8fda33f1401de2640414eb6a`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=2, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=2]
