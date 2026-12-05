# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-2c72c50d97b5e5a662b21e2005b4e802ed385942c063a227c49b2933f1d8b351`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `7bbad66de4299744f3856c339e30fb0ef36272550c5e5ffed4097fcfc2d6556d`
- Inputs SHA-256: `1e430398896a0cd02601fb517d460b71b318c0779b425ddaba4e47a476b0dbc0`
- Body SHA-256: `93b56bc2c5cef3fed4dfafce81ec1581c23947519647fa19532618a0e0fb54ef`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=6, price=29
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
