# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-51d60f202b5d7e262ae52ec748f10283bd4c7d9193e0755b4eb1bd0c3f2f9845`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `38cd9a62e24b5b321ae42401caac25c3d1ee26bc174db4faa8ed48111bf813e8`
- Inputs SHA-256: `8bae4be4219f133b98f0baa329e9ca100f0c8b0c6648b9969dbf0bcf4f4a796b`
- Body SHA-256: `ec0b4cec9b760b5680df56666d1cd979b201f8b876a42158c376d6cb46a5cf32`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=2, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
