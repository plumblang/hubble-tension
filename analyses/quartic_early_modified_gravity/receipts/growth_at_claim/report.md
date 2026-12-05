# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-c062bd48e044abefce63a407d700becccaaba1003eecc79117137e83fb517f43`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `ad2dbad2b97ed7cc10b373d0a5321bb7ac22cc6405a13f13710a704fb341181e`
- Inputs SHA-256: `6f3f2519d28c45f4e64c9cee2da14129a3b22d928ad04c5719480daa35261af5`
- Body SHA-256: `38da74c315d92a542e71c34027d7a83de626ccdaa3b91e1a8084fa15a17b8497`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=3, candidate_assumptions=16, price=32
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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
