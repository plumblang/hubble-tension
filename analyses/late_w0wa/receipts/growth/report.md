# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-e55f9e9bf8b674ef84749aff170cb4dcd17826e9dad158e2f1d9277673d68ccd`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `fd1f0140d0fa96a407f50d06bb0910969e4418b0178bf31e20c3653d26e8bae7`
- Inputs SHA-256: `9f7b991da31f6ce29980c7dc37b6f3e2d3e914cbf2676640aa90d029a37ee392`
- Body SHA-256: `793a927d21c05ab0edfb3f64465c3b348fa02893932977cc6df2835467c31605`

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
