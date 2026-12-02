# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-78f882e26ddecad54b17ccc896d778b7854f64b91cde4d6b6ef0319489f752ab`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `758359f5d38b1ca13fb9a341b5692026053648658c4cb896536e558eceb3745c`
- Inputs SHA-256: `fd000043323b7bd24d7606aa243773c1a69de96c1091cc37889fd9b951361485`
- Body SHA-256: `0ce70c3539b80475ceb76f152dd31fa402161d940f2c24097707325230a9124f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=15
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
