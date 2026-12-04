# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-0dac885bef32dd720b605f2edff4eef0f9813d7818e388ba79c7b0bc47148f95`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `76cc5407f311dc95c050ab5691ca3ab0ed80212b0a827fcda27f8fe1e3b5a429`
- Inputs SHA-256: `f589c74f35c54e864b1d8bae29920e980fa4834640ab7a51b1dc10871a0acf38`
- Body SHA-256: `216fe2a767e85ff7d5374b21a8b8e1caec30d1c42e5b691f99187d8acf1cc725`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=2, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=4, ontology=2]
