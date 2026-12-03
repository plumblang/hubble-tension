# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-34b1302158cac73f0551fe0a700ce545c187bb81efd2ab1299f7e4444865a078`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `64bc0c26120dbc55bf7f48bdf736e8b8e26599ae3124234c6c17cc502011d6d7`
- Inputs SHA-256: `cfdb9409351d9b08411b0664600d347acddf254bf5f35fc5121da67dcb72ac94`
- Body SHA-256: `8bea0a60bb57ad8c8929717a6647cc4f02f2054ee6b6c8fc56bbdf141d2787d4`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=2, price=91
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=1]
