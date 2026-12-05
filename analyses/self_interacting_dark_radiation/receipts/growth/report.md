# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-b2f8731c2b71c897220b107f901503a43a48bfade2bfa17343f61e1b0e22dbcf`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `0fa340c98f909f5fee6a1a1e5a68c580accae3f767f0ebaef0ba0483bff0c3e1`
- Inputs SHA-256: `9c6fbe852772c71058c2a8759725c630e10401612c2a5f0b93801dcfc1324962`
- Body SHA-256: `7e05c3a114ebad269233a348b6d5acb1835724d114c297fa07153889d31acb24`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=8, dropped_assumptions=3, candidate_assumptions=14, price=14
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
