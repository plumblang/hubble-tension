# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-34fbac9fc5252a64c91fdc3c5b1c9888f0bb06f4bff74d5de504ca7616d7f163`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `46c37862b17db059eb5c2722efae70a7ed034418aef59a987394e9545e1a2e22`
- Inputs SHA-256: `6c5bd03966104a5032c3069030d88bb7b4bb6da5822cc5c294cde910a6fbc3c4`
- Body SHA-256: `ccdc4410b679191be92543f636e5c2e44b446bafafca322d4d6e3291fa97b0e1`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `F = 0.675`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
