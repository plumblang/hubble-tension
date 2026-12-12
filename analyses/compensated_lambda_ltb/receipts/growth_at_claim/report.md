# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-cad59422cc40f7288985fbbbe9e7245fd5c1faacbad4fbb06a661255c69bc38a`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `c1a898063e13b792ad7a9c69cbc21a2201096e933777ca00923592ec5048784b`
- Inputs SHA-256: `1a1c22f2a3fa31c6c38c3726635c25792845116595d9683072d4105c3a9e8042`
- Body SHA-256: `5b06aec89ea03a9ef1bb3592c71df245c2e5974e7dda6967bd0f289b79d250b6`

## Experiment `growth_at_claim`

Theory `compensated_lambda_ltb_at_claim`.
Published fit `camarena_p3`.
Unfixed coordinates `M_B`, `b`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `compensated_lambda_ltb_at_claim  declared_domain`
- singletons `boundary_redshift = 0.1501731157`
- singletons `central_contrast = -0.0439483394`
- singletons `little_h = 0.684`
- unprobed `b, M_B, delay`
- unused `M_B, b, delay`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=14, price=27
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=27  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=3  met

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.shapefit_response` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.velocity_index` | `RegimeApproximation` | — |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

## Assumptions

| Group | Count |
| --- | ---: |
| `discharged` | 0 |
| `postulates` | 1 |
| `empirical_floor` | 1 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
