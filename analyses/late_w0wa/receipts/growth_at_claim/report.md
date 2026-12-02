# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-96a86f22024b127d62586ba7eec3cb3f786a46d7414761c4c804e571dacb681b`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `798c8864fc16ed5f72cd7a10555ecf1ae8d10d6955c40271ac58f78019e701f9`
- Inputs SHA-256: `51e12bbaf9a5113d6241939278bc39990ed947e76ca35ca4c5edb106d21c4870`
- Body SHA-256: `c5a1622682111a75102a5bfc32cbe5973f80c1f6278f6fbf37bed40e9ca6f845`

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

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=6, ontology=2]
