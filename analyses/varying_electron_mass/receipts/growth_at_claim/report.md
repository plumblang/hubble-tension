# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-1591a1bcbffda86571a9c7c99b6d3968d7681f280e8883fddd2e7e638e76004f`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `37d06241d4bbf9540870ace2a2f5453543bb574a67deb234027f66ae05a4780e`
- Inputs SHA-256: `7a5091c49f73652efba19740dffe31bedf33ba563fff535d8946a75c0d175c63`
- Body SHA-256: `4ecc14eb7d3ade32f27623c3e197dba59d884979eaa89666b27127b032ee6e7e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=3, candidate_assumptions=1, price=17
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
