# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-bfea411968ee0cf128f07ce94b969a3e3961451b7c3c09aa1104d59ddd35df86`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `b9c9e9d91b418533842cb4f26c0cd02cdb8ceb16793c4d595ffd049b87abae6c`
- Inputs SHA-256: `fd7a035c674c32ef78f98b3634b58c842ce3c43beb3e4c5d7d3c824e76c3c605`
- Body SHA-256: `e5d02351fb11cf1492d14933014eb05f6ce49d301af1a4d1f488fa0928838ab7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=13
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
