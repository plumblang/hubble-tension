# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-fc6710c8da0267aa6df0eefb19ff52346d7a82a005da200e1c6ce329347ac035`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `aebfe19c90e075dedf9c004617f9c1bd89cfa50f9c1ceac9f3e79917bb49a08f`
- Inputs SHA-256: `8ba2b372d578045fa318582070f648212f2591cddd0aada1b3586aaf1079613e`
- Body SHA-256: `d2e8751fe93d97ba9a1d4828d3244d540b74418f1e216da14de25d14c6cdfb1b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=12, price=16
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
