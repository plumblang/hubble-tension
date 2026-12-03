# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-a4c14ce097348ed89c595b944e2d5f5901e5e35f73f9f28fc5fbd284af1c5acc`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `38cd9a62e24b5b321ae42401caac25c3d1ee26bc174db4faa8ed48111bf813e8`
- Inputs SHA-256: `97f1c41519471fd3136355a38e8c07804ced84c376123534c46866a3512bf228`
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
