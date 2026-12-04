# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-f50c70888429f240e13f913ab3d87bb2d5d4ba1940c341005689dfe65d87b2e6`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `d12e059c7a5b011f1a58f8c3b2c9fd185ae9570f53ff5ab614c23ad4055e0ab0`
- Inputs SHA-256: `fb0f816feb35434554b7cbdc5fbff05f75ec216d6587ed94606d7db8e1d0b395`
- Body SHA-256: `6a574bbd33e32bf7148933eb5c7573cad7c1a953791c719c6b932724ddaf3049`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=100, dropped_assumptions=3, candidate_assumptions=23, price=105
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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
