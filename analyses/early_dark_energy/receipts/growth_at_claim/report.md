# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-80d79e1a0d51dd7fe2e692dd16e96d0fafbff25d1dd59dc194222572e63138a6`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `24811d04315ca05d931f564e79c98a36983470896358119bd14124e8c43d3fb9`
- Inputs SHA-256: `3b95ad9253b514d6adfcad1cccece8b880e62891c95456494d38b83fb04efba2`
- Body SHA-256: `d3f3c99e32e0662121c4161feeac18b990f45fbc28f088d4a23e4173b4f8a456`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=3, candidate_assumptions=1, price=17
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
