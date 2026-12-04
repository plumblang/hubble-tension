# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-76e658234eee8f9608aa2f3fd23bf006b372fa3c63e1731706b943bc60225ca8`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `c2fef17aadd1980edffe941be005be554e836271543cf797d29c01ec10a79055`
- Inputs SHA-256: `2bbba6f1bae47411623d910160530225c6edb3ed4f9e2cba877568e89f045a1d`
- Body SHA-256: `beaa30061e2507a34d1374cb4d41b575ae25dc3e3c9a1660cc12d9eb51b1df81`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=32, dropped_assumptions=3, candidate_assumptions=8, price=36
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=7, ontology=1]
