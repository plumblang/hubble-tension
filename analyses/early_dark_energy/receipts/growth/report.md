# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-44327a3627a16fe537ecd64b0c0bfe3c90cbea993500b564a423a27b5220d870`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `9abceb7b696e12f80fd558c1de0b4a3fe7737e8e063bf31d200251d61c51958a`
- Inputs SHA-256: `d5f4276b86b68b310b89308f48fe74024e7e7673a6803de52e9eaedc459d8021`
- Body SHA-256: `91c7b103edbcb81787b738479269e8b6ce52e7740ff1075dd972863907dc5bb6`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=16
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
