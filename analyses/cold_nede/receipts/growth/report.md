# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-1bb6b46744b06121f16a26ab2ed988970c7063af5a267bedf2de16a3e27215af`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `6f739596da9e5e8df8e9810c062764beb54303be3d3dd33968915aaa76cfdc5b`
- Inputs SHA-256: `eb234c2ccdd4a518960ba7aa7f03caa9f225f93b58c2139a0634423e79d9bd43`
- Body SHA-256: `89acd648bca99c45cfd0c61aff31742a7021da199f0fe0b125f7b16d20ee31c0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=1, price=20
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
