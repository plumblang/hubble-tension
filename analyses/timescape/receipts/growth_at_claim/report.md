# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-f21dc5679700703051033525340d3eafdf7839f897aa9ae9fd6c83f1e19fa956`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `dab68a53346c167af6485c61eaa1f26c5f443359df029aa7315a07acbee7e3ff`
- Inputs SHA-256: `2b751c450bd79f1071ce8e5c6394aa1367f39f9b5771ca29464a7c33b8bacbf7`
- Body SHA-256: `d06adff880f6ba80a0379b732da140e13c25ba433c311f565e2710da6aa19474`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=1, price=29
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: H_bare, M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
