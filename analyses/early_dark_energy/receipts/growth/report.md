# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-c1569118bb5462db5aefe1da38eb79e72ee6f78a2693360807a99cdd5b306c91`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `57da1b3e935f6b73053eb943e5cc4b4c9e76c9273f26b0e3f0f41d641af01ac5`
- Inputs SHA-256: `e5527d3d01a87ba9211782a4378d74af4b6a3d471030df200f9012e2e59c1d34`
- Body SHA-256: `e34c856a3a62fe81347fd0437b8e9df0f766d664289fff5ab048845f7d939083`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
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
