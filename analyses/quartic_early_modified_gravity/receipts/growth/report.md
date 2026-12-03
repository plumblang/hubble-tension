# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-800f69b884f99036809e77f1b40791bbf77f6f54592bc579ffa9358ce6ea9fd1`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `d8b6f055b4d10e9d2e8f8523ea2f5f695f579705e74e399bb5f71507bc4771b5`
- Inputs SHA-256: `a197fbbb8fdb59f06a31dbf6ee03f75a793dadacb04b0cfba0696b367db23b54`
- Body SHA-256: `8c079f85e113b582d91019fc5dc1944033aec18f463ab4ea384f5da12e484c99`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=13, dropped_assumptions=3, candidate_assumptions=1, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: b, cdm, initial_coupling, initial_field, little_h, log_potential_scale, neutrino_mass
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
