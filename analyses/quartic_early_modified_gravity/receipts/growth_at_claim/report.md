# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-f113e955c76868e4f781e8b83b8a54e9774d78b31d203c163016256908251ff6`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `96d93da76566354756eb60cc0c53d99ef651b4e5c8d75453fe2617af5e0cdc45`
- Inputs SHA-256: `e56476bc9466f8d8f6e4b2744da44a800a9e568b53d08fe275e8eaeb7f8cc91f`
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
