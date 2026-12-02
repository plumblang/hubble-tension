# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-52e55d06984d69cb43cc00aa5d93462470efbe8530d3ce70d5f08095819c83b7`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `a9c47f150aac73cdb610c9719e94ef1e9f7532a8723d65111191e682e7def1f1`
- Inputs SHA-256: `abb8338d7de0eb462fa05affb6d0c4d449975ec576f084e52aa959bb885780a3`
- Body SHA-256: `222c881606c0e61313ce0d5db97ce389c095ea05c5c3ad2c2db829ccd9f8c403`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
