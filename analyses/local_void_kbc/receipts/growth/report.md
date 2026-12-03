# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-db0dfd45166f08f1baf38c535a82f916949791b6d183de16bf6a5680893ce94c`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d19c4a011f47972b0f127c84dcb6e1fece6545cbcab7e42f5b725cb0f5fb8c8c`
- Inputs SHA-256: `2c7a1f634f75609e7ab831f08fb515ff064363e8bda384fe7bc31e2b876d66e1`
- Body SHA-256: `6b0f94fc9864c2640c273cde56b5a14bb9a8d00416a3256f48c097b60365f089`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
