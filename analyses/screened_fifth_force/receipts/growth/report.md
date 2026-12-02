# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-1b49e383dcbad7ae95218d8465b38c881792bdba41b07da677ce64dd251a7c2f`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `10cbd95d4f3e95314d00c58c8e58b8144c80087775d3aba15782030a0d1c0679`
- Inputs SHA-256: `3a963a070e0b42a2c6cd60cea470f3027d0cc7cabc530ae8bf80637a8a099b81`
- Body SHA-256: `151103947bc87ceb769cdd6b0125af1fe2085059de4232ede2f5ead9b56e33de`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.hubble_companion_growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_lrg2_shape` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.hubble_companion_growth::shear_s8 BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
