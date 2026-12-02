# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-9b8d7bd9aa0cb0646f3b818f65df8203c4a88d6b6f48c603993908a334db000b`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `862785190342637e10b4915ce431257ae7980177d42a6d8684ef3c255bafc682`
- Inputs SHA-256: `0454de256bb2689fd8406931162544ed221ee9af4f860c40643393813c5fe1ae`
- Body SHA-256: `eeea18059b1b385a4ed4c5453ff3c69d03ed407ebdf9ef6ede47d00189d6b6ff`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=12, dropped_assumptions=3, candidate_assumptions=1, price=15
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
