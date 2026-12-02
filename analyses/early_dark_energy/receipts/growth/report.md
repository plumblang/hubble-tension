# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-159a6b8b48e5d8fb915f480a5ef051a356ab2e4fda479402b2907c4206698170`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `0edfaa1372d9bd082d2eeff2bf03bba912764e71da0cda2fab70f2b6326bfd22`
- Inputs SHA-256: `1e5f36e14e8bc6e7f8c1fa05b029781e9ba272a68cf189d8c2858bd79db62bd2`
- Body SHA-256: `63fda8145e497008c94f0f6e4e5976dd4bff84c95926dec7a748db43384b2e4f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
