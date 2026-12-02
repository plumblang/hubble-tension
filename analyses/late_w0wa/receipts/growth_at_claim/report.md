# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-d522fa883066ba47a02aa724f63235338182137e52120d11911e656960c76c80`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `be101210f0ecbc8a3e3edc8deb2c8f0616f3f2904c29911f8a751911fd30bc1e`
- Inputs SHA-256: `fde69401d75d0d4676b21c0161842c9038b671377a287a7faccae13e4b64b269`
- Body SHA-256: `7c8bfb43dc98be1f1fc9f154ede35e137e44eb6e8fb54a56b8449a9b9e8fd163`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=13, dropped_assumptions=3, candidate_assumptions=1, price=16
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
