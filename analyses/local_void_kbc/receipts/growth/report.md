# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-b8d619c4dacec2f1405370e1c66bbe068a1921f183e0cd7dae33dd29716676aa`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `ff441620424c573fb5c2445623dc70ec9f7f3975a1dffef3add645b1cdf559cc`
- Inputs SHA-256: `19f900c75802789133094f223b836975938e7ca5d0a3f084a8bf14605662e5ad`
- Body SHA-256: `96793e4e9389fec6cc6c53429b6e28652473afa968eff39d12168c83d0f97ecd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
