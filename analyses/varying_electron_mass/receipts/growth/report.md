# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-f1c6c1cbe4ca8a630df2030e98ed0bd393f41bc457b83ca936694066d58c9864`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `abaf72447b59c867a08a1c80bb30204f77aed2712d99d1ffd849ba8aea77fc03`
- Inputs SHA-256: `1ecbd37c50b90bde8af6b5be47015627a20c51be677d3a8e06806c8ccf39da77`
- Body SHA-256: `e8406f563c2a5340528d550f8e8d460ab43777a84a67d011f76a5164f9fdf6d9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=15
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
