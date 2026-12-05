# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-b14c52474582558dfb13099a4c4dfc262ed1ec0f9571fafb05a5655669089890`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `7f9b984bfa46bb77b1e7506aa720531870071889765cbcee8f23a93e625c9921`
- Inputs SHA-256: `952b7ef3937365a03ffda1019ac7ce6f622f39f0f22274aa3275ea371bf6d50c`
- Body SHA-256: `2306c2c00c5036c8bdf3c9cbdaa3b557860f5626b84e05a8093a40e797341b0d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=13, price=16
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
