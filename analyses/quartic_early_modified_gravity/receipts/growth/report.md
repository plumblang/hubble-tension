# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-a7bb9900e421caf37fbddd36584253466ecd4b5f8df2d11beb0238386b34e2da`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `d8b6f055b4d10e9d2e8f8523ea2f5f695f579705e74e399bb5f71507bc4771b5`
- Inputs SHA-256: `8f5daae0a1d19bb7c366e4af2159789e1c5620252ab4efc5186ce26afd601134`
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
