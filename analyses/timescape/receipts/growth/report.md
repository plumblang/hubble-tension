# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5fa00aa1e2f0e5f2d14b0cbd42445e6b8bc7382ac77114e2c1075ebfcee96065`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `c136e6e632e7c7d524b7d38e9780e8ef459907b1f6586db59c9765f1e3cbbfa8`
- Inputs SHA-256: `59e8aec32fdc313eff6c633e46507d28a94caff5b2e4e3bd70c6accc4d59afe0`
- Body SHA-256: `c12e034bd4f8afc5e9ebfd0c18157876c300618de2c6ab1c886a06e34a94b8e0`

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
