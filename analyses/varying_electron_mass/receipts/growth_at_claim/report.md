# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-c43aee210b74150862908efb9167914a8c029342e12b50c6aa1331dcbdb61a0e`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `8de79fb91008d8e949d4de11082d927ca74d899742a6949ec3fe596c92bc72a1`
- Inputs SHA-256: `0d518f0d883f390437fcd872257b61a52358ff6fca6e31aceb724883d511360e`
- Body SHA-256: `aa13f157e980e9d97c9515a74505e8468bc59034ca4eb392467d677da07ea719`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=3, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
