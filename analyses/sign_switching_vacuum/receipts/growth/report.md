# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-c8ec7c40a7f1c3568fbdf1b63e65f9af7e73e62d00ad5631b1d4293a202bfd29`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `8fa777f8c660443253802f789aa72472840f7b187fdf834b3c5df8af418a00ae`
- Inputs SHA-256: `25c59dcb07331dcc1f707301898f5d84dde00db4eec1d2b1f697a0b29d4b2a66`
- Body SHA-256: `d074a15d3900a62d6c34b24137e28fc01b277c2073b65bdd5284191528ef3096`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=97, dropped_assumptions=3, candidate_assumptions=3, price=107
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, mass_coordinate, zt
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
