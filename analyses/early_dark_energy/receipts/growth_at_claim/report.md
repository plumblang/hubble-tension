# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-8f144aa04cd132eda0f0b01baf276c6ad3cc476911479a6d4fbf3196d5e9fb6b`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `570da0936cc403d10074ec844ef22b62e79bdf4496d76c63637526c0b71c1840`
- Inputs SHA-256: `36773ca45a1853b7fea41aa3a3762fc28bbc99f36d9f97c5ec2395d64d994553`
- Body SHA-256: `78da9825da8bfafa3b9e225d3db689670adce6048e997514149659d0b011dafd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=3, candidate_assumptions=1, price=19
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
