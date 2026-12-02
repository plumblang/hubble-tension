# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-d49228e9645cabbd9de271f956d7994ee74c018a4f3088953ffab3f9b3f76429`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `ee171f76fc0158117844884cc5ec6dfa7ee20adb65be4686be3f6e8ee752d87f`
- Inputs SHA-256: `c0be0eda6aff3e0b420d3dd5058b39af09336615b30a0ca44ac3db4563de71f3`
- Body SHA-256: `356e07760de0718c9009e231a4630cc9e68a0e2e6c31443e5c3e910481b6318d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=14, dropped_assumptions=3, candidate_assumptions=1, price=17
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
