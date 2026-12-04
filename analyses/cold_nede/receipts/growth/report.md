# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-92cb74a2ab57c896dad1148257c9675906c354f34039a53d0429fe7256dd0ebd`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `22b6373afe40f23b3a9f2b4dea258bc76df8134060dd6f87054f8e23ff6f5e47`
- Inputs SHA-256: `72bd209e97af37f7458faa96617a83e40d31703ee6483c518fc4760937813d0f`
- Body SHA-256: `8b68750116f6d64fea081b51c2b125b82158dca3ebe6fbf24ea5dfc4e85e3819`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=1, price=20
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
