# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-3661b588ffe92ce516db2429f52db8cc395c9ccfdf60cefd2f3aebbdea3f17c1`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `866d1bf5e89d27fa158f921bcd33efdfc84b13dd7db96315570a81df9a88c058`
- Inputs SHA-256: `0b396ebc067a12305fe9d201084f98746c28d6abe83e0051b97fb4d18f1bdeca`
- Body SHA-256: `d89edf73e013dece094224d845d8f70b99373e1177949395f06f0514070f25b0`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unused Parameters: external, radius, strength
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `external = 0.055`, `radius = 228.2 Mpc`, `strength = 0.0000376`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=1]
