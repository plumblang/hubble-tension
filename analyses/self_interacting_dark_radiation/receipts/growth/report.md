# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-fc0526df3d6c6b96bcfbc254b10237a6bcd39d994146edfb869768a19a00270e`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `24a54078b7f6d6bffe9aecbf6d8679c9e212a1cf19ad82950570c933fa5326a5`
- Inputs SHA-256: `4b400f618ad867c12f10f41b3ebab5424de4c9c3ba32e6b7e4fca01c8c10d641`
- Body SHA-256: `5f87da50b09350353f6d159d3f39b37b06f093d1b152f4eef94db226c2082d32`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
