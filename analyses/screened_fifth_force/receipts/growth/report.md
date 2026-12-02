# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-9f0b0a7158283eb085eec165d5e5b707fca5d2df0126942f2e6f1e8303a71dde`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `5e397cfb6d07b9c0e47e480610ad72a5b073b1c30742f194e8bcf01d4b93c8e7`
- Inputs SHA-256: `b94e528c15995a42e268b38d0a58afe41d50cfa88cd500d2e4679bb2f06c4008`
- Body SHA-256: `e62974bc69d3e73ac8c3a25e2717f43beb10bd1b40db19bdd0883baaaf0d86ef`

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
