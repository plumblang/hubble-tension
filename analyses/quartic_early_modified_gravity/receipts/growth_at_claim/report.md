# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-cfd51b5c568f9ea46a7cf0ac4682a4ba217f9d3cf89ba48a65e52c79ac87bb25`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `96d93da76566354756eb60cc0c53d99ef651b4e5c8d75453fe2617af5e0cdc45`
- Inputs SHA-256: `0fe4db6382ee182b0a037ecf59600091c6513440a1a3c2e4e3edd675ed899191`
- Body SHA-256: `e6ef47da50b5a075e59960c1a74435b2b3368fa531127aaf508e529db789099f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=3, candidate_assumptions=1, price=32
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
