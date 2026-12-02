# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-7718d425daf52f4609d3ec58f558eb7359f79f111bedeb24bdf1cd9fd5814bbb`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `aad1ad29eacceb9054bc11248892aa217ec3391bcff14204b15a35525ea97626`
- Inputs SHA-256: `0733fa2e67919e0f5d1d14e04dcde059ebfcaa5603718664c3e345ef9c19f31a`
- Body SHA-256: `c13cdb11876fcc80d4fb1bac0233513cd98379045b585485355587fca47245fb`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=1, price=20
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
