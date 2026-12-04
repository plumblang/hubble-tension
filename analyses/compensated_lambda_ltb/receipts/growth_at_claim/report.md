# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-f2f28a949e97522ab5cb18d8660f5a389114853193d2410b4efc09ea0065d7b4`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `8ef52d95244e22637db6fbe2f9be2cb03929c792eda8334a254a9d6d5e7d91d2`
- Inputs SHA-256: `39c0b491bc9bc634ef5c608447191a7f217af1999c647edbc9ab9e1e3130d784`
- Body SHA-256: `62e43423b0cff1b34a7866b97738da46a9db7f387a8d37434a8c9549d7467b80`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=1, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, b, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
