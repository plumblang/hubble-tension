# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-1429b6440b39bf46c33e853e3e312b1624f447cf688b5e7043f6dcdf39e97168`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `d19c4a011f47972b0f127c84dcb6e1fece6545cbcab7e42f5b725cb0f5fb8c8c`
- Inputs SHA-256: `241cd752c2e605bf8b9ccaab3305acf87207ada9f16f0e1a2809ae313691efd0`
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
