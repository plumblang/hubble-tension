# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-0ace56960ccdd78a38c8bef43efbdaa76dda1c38b51c870284d2e2f05231a5ce`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `1ccfe4537272b03859c05e5c139a44ea12c7be7341b8376c2516e3f6bfa5880f`
- Inputs SHA-256: `c4c0862b698d8029b9fbec90aba1f2dbe30c6b1aa37b8be276fe41744ba1bc2f`
- Body SHA-256: `85f30caa00598547c3cf38ca9d547ebb765a81d2cba31b441cedbf1cc8a22af7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
