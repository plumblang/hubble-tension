# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-cd042d58ef0a63b20f923ec3a0fb8b3493ae4c084654b8e0d1846f374422e351`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `26c3964a71002ed3286d090cb19deba9d6be6b790b169431f363eb4f0d2a7991`
- Inputs SHA-256: `ca5d9e7d1ee4d98c0aa99c09625d3af5b1bf7bac93a34d78679d9692a994d9f8`
- Body SHA-256: `cbbf1c0ccc572d9258effd6cfd7b54a3a8a3a91c0f561fb858f2750165ac82c9`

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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
