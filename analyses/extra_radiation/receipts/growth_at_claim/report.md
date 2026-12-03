# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-33154f7996dbaf8400c431d62e43ff4bcbef89fbadfdd41d94a1e6c6f756b8ac`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `8f9c829c3d91a20de23fe66096bacb762a75c914bc8acddc9d7dc31fd1459c13`
- Inputs SHA-256: `6651df624e45d5aa82580e09fb855dc7112019be847185e75b84ae67395636a7`
- Body SHA-256: `46f8ec15de3c6a8ccb852a1a2d0314f66fa32330c326a240a0ca55b25407fbd6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=3, candidate_assumptions=1, price=12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
