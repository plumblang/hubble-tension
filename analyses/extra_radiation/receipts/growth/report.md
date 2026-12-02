# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-1999ba78479133c96352c3921dbab9c73a230be89fc7d228bf18e73d51cd83e6`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `7224c1cf9f1343edb4c05b97a7370f36be55837a36ddca08d4954c8503ce22e7`
- Inputs SHA-256: `e58f67206086da8b06a9ae3acc170dad015766616d147b9b784a773da2be13f8`
- Body SHA-256: `c98604a3df2097630ecb47611231c55b047c272b11b9151cebfa1f9d34a3e142`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
