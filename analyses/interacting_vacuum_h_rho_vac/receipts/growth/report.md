# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-d44e92bd5d4a6c2d1b1259f330330801bec05995b25f9fe6edfbcfbb9145b573`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `6b4177bbcadcc7ff096c5fe31052b47cf995d44a0ccf8a6103d63893259a27b3`
- Inputs SHA-256: `6df19be23f1bd2a3c3527fad2a336eee8941c4147b43a552eed5751bd8ab0844`
- Body SHA-256: `9d65f0bacc3915b35a2333bb4ac6032513d1e09e95754edbd97496a68f81574c`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=3, candidate_assumptions=6, price=202
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=8, ontology=2]
