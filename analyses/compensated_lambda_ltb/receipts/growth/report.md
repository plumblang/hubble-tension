# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-c97024b606a15985f95c980fe9196de681bc65f2ec98f6bd7e2bffca7182014a`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `50bf3f6982f687ea57e8ad6157cfe92ce18559631fd66bc4e6658371b64288ab`
- Inputs SHA-256: `00a0ce73e5c156e248103bda8222bc53d7dbebb3fc6c508c0d3497423f298602`
- Body SHA-256: `d07ebe62012626303e6d27b89a8651296213ccbe0dc20a9dbe052d2e1c0478bd`

## Experiment `growth`

Theory `compensated_lambda_ltb`.
Unfixed coordinates `M_B`, `b`, `boundary_redshift`, `central_contrast`, `delay`, `little_h`, `matter_h2`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `compensated_lambda_ltb  declared_domain`
- unprobed `little_h, matter_h2, b, M_B, delay, central_contrast, boundary_redshift`
- unused `M_B, b, boundary_redshift, central_contrast, delay, little_h, matter_h2`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=7, dropped_assumptions=3, candidate_assumptions=8, price=17
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=17  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=7  exceeded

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
