# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-8ff3e5a75e528ee02dfb6d2abe4639c4e3b6dbb71d6cc6a59a86c83032c7927b`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `315cfef7a069783bae6638c33d202d2aaa27de46ce9568a8d742b24b05dd42cd`
- Inputs SHA-256: `c0a7229bc5289164d06b050d5fab9dad876d836abf22732077b0a7011731df37`
- Body SHA-256: `193ec9707b0144d583b3e28e64afed0d64cd3cb87af0d6775aa5d6fc0c1efdb7`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=1, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, boundary_redshift, central_contrast, delay, little_h, matter_h2
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
