# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-3cd60b77f3e1a7d8c61f7333c400118543a55267761ae3a44374a210cfcf59f5`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `3721b7ba255022d5b468825813166af06d1d8a40a3b2e3ab5d3b61e0fbf9681e`
- Inputs SHA-256: `a55480d923296ba5058e557788071eac80f1fc1e1776dba020efcb0bd29f9be0`
- Body SHA-256: `4d249d4dfa0b07a5b72c4a9b9b870307fa3c3c35a032b49f6f5ac34824053530`

## Audit Summary

- Status: `vacuous`
- Next Action: `reduce_freedom`
- Complexity: free_parameters=7, numeric_literals=190, dropped_assumptions=3, candidate_assumptions=1, price=200
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, delay, little_h, w0, wa
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
