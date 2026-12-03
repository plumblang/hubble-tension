# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-0e6b14529e9788a92ba2d5b6f555fab0962abf76ff8cc06f7d539adcab095f05`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `99efb10472e745aeaf6923b8f3fee990b3906ff2706dc75119b9e63b9485acf0`
- Inputs SHA-256: `26b9cf820ef97b7dbd5fe2dbde877955039c30b139c806783cee85cf144b230c`
- Body SHA-256: `5a674f5db7791ebfe2ed4bbeb34bfe863443b8a7ebfdffb3277fe6754d8838f9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=2, price=9
- Unused Parameters: M_B
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
