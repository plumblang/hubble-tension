# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-892558eac8f8fab4c4f1270b0e5056c315b6d6dd778b39a5e2ee5d42889a3024`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `8079a8a24956e0904e246984fee80f189030fede8cf710ed5d09638d8a051087`
- Inputs SHA-256: `8263bbddbf4b44c1b407fa12b87af6e60f271c6b402fee6a325b317dee37aff5`
- Body SHA-256: `f4230858de180e9fb920ad930a889216d5c2775108ee1cff24fa145a58926a89`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=4, price=20
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, little_h, w0, wa_fraction
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
