# Plumb Receipt: `analyses/pmf_phenomenological_clumping/candidate.plumb`

- Attempt: `attempt-59723df2540987d3c679b619f08768ae2c7e281317506a2e1b1450177c8b6100`
- Target: `analyses/pmf_phenomenological_clumping/candidate.plumb`
- IR SHA-256: `e75d822ab1484e4508c4bc90cfe83874d8f337855bcc0ee66ea98996073b7b48`
- Inputs SHA-256: `0518db24a84f8f674782c85cb84d20b2ec7677fc37452cc46e4ad74f2392caec`
- Body SHA-256: `10e3d01d5bbf94cded9ea40ee881f39c7a3b8f7b0633e260495080b8c2307712`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=11, dropped_assumptions=3, candidate_assumptions=1, price=20
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, clumping, delay, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
