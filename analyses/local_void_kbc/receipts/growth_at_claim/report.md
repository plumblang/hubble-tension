# Plumb Receipt: `analyses/local_void_kbc/candidate.plumb`

- Attempt: `attempt-4a12e38c05123c6b7d04f55a9c723d119205f18eceb195ff51b6fff6211307b7`
- Target: `analyses/local_void_kbc/candidate.plumb`
- IR SHA-256: `feb435b6a034f3de765d49212255b4b60dc98aa44a15b07d2fd1e3fc3eb88ca5`
- Inputs SHA-256: `ff9b8e46851d2f3721ce9c64e65db637d83c89819f9464f17e361a2c24810588`
- Body SHA-256: `d5b78347992c1e7a4ae4b7ea455415cea2146b08933431c9efa79fb425300e7c`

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
