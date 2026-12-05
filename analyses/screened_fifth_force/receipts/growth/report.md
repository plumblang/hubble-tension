# Plumb Receipt: `analyses/screened_fifth_force/candidate.plumb`

- Attempt: `attempt-30dceb9b4fb69da91d062ef0885788e1f28be3a2d6ff1250f759cb5c8a1809ed`
- Target: `analyses/screened_fifth_force/candidate.plumb`
- IR SHA-256: `842c8f71a3c3858f84e277d0855882a0abd3e5e9008c0e3809b80ab635b2e0c1`
- Inputs SHA-256: `af9a1ab0ed86233879f6b54c6169f69504dcadc246614e8876a251402c9354db`
- Body SHA-256: `9c8ee2dfaad9b57e234e5ff343692756feaec96cf0f04b85d3f29c47f7a36299`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=6, dropped_assumptions=3, candidate_assumptions=7, price=10
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
