# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-fede52a54b31150be6642b4bff852eb312d0898ada429ec84f491ce2f52291a8`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `a81188d60ea616e974e8e3a102ccc6237e4dbdb4d023111d4c9dc4856779c010`
- Inputs SHA-256: `73cac315daa4f4e8143b4b112a74e3250e0f301e1e52546e79396a16d7270754`
- Body SHA-256: `c2fa93694eba9f2d1537d9c62eceb5bf73236a47a6ed578f6f3a5fbafb6016fb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=3, candidate_assumptions=4, price=22
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
