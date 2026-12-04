# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-4475eeaad650c4acf84686940a00a6461860db350ecbba81917a63b9f89d8413`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `6ccbda892a4cc9041ae99c928c42797deca457cfc646bf7f9e2c04c5647ecaf6`
- Inputs SHA-256: `294d34e94766828841e03219e3f6df40353d6a4683ba23aad5aaecb50de7c699`
- Body SHA-256: `09cbd74289c3de6d4ad9753f1eb72bc30664ba1337fb2179463e9e6b608091ab`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=1, price=15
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
