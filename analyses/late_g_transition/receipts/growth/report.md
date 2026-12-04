# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-80b64c02701c1de04e9ac7cc2d4c93590fe03ce90c671a502c51e6368e01ff17`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `66eadb3eea7c63eccdb24d00ad8a928e9646deea41974ca12a03301322cbd975`
- Inputs SHA-256: `3f3f247b8d4d2baf3d8a47a14af29c3b9a09261bf8dbc80f5323b2fe23bd73df`
- Body SHA-256: `4d06144383f3b5babb255859948c11a54ea2644f227d71455ca8d098cafdc820`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=2, price=9
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
