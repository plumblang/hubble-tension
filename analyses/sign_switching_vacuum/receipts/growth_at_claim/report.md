# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-7030c088ba82c3c9579f435e09b638ca3c1b2a32f2989d09a0fb7355359edf3b`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `57ae66a03894cc5cc2c31103bc1a70957f663b8a75c2371f16ae9960e7871314`
- Inputs SHA-256: `f54fc07c11e3782778ea203d23d952a2702ea50f6f1ef927ba9983f751bdd1bd`
- Body SHA-256: `6f4c075edeb5d64a71755c380675d681637139b5ebfdc9b86093f84d0da1d825`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=99, dropped_assumptions=3, candidate_assumptions=3, price=104
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=5, ontology=2]
