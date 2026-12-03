# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-690fc729b34a8123eab720fc03f2c46075f096b238152a7e5f2443575c4c26fe`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `fe9507471383d2ac3095db973e2490c766090d0ca2367577116750211f4beb46`
- Inputs SHA-256: `c1278bda51685e64142cd864c14e06a0022e38b4884f30b964a77791d6a279a2`
- Body SHA-256: `0ee219480031729555f02fad911ef0f51b35beef7b171c91309889ef01071073`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=4, price=22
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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
