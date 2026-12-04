# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-fa85bf3cc82d1800f146a8b5a5bd314b3374fd50e848b23bbc914525f4324e53`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `2ea1b2245c5f083e04ecb85cbb981bd136e60ec32215c762c7fe9d9d21673506`
- Inputs SHA-256: `8e23ba2f52c77b19411854ac8199473522ee42086580b92d2f74ca9047a25b79`
- Body SHA-256: `57be203a164467b54f2c5b0d958925bcb113640ccb9c9b032e585504ac636b79`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=2, price=91
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, cdm, delay, delta0, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02236`, `cdm = 0.11722`, `delta0 = -0.00050`, `little_h = 0.6856`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=9, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=8, ontology=1]
