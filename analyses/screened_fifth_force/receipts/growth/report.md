# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-88186282f137b425521d811fa453c705ee9010fae74b159c40cffeb2415f278a`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `3e3398dd1ace8f3c61a5ea76949a69e1fbe73d615b1d18d9ff1220212cba41b7`
- Inputs SHA-256: `f5f4f039109b14c3ad7a2b2cdfc8550901f7858429953ffc25d86172453e2368`
- Body SHA-256: `cfebe7a886b6ae690876ae3fbbfe011cb13103b81c51ec4ffcdec45e3eb5c951`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
