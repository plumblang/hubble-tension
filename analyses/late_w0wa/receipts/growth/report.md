# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-ed26fd74a4f42253d0caa46cca247eb802f7377f6abfdeb45af0653f68c461e9`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5efcf514cd47dc3dbec7721e8700d66d7deedcb2f54ece1a255ba51eaa64608a`
- Inputs SHA-256: `3562bada8df19ad6a7da66f1e3745a9986caca2a9f3da87d1d4c2fc4a2137ec7`
- Body SHA-256: `b34a4931f22865506c9c0dffb2ae0153dadd69a74bd616e00e9b56a18faf5515`

## Experiment `growth`

Theory `late_w0wa_prior`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `w0`, `wa_fraction`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_w0wa_prior  declared_domain`
- unprobed `little_h, b, M_B, delay, w0, wa_fraction, cdm`
- unused `M_B, b, cdm, delay, little_h, w0, wa_fraction`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=12, price=20
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=20  exceeded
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
| `postulates` | 2 |
| `empirical_floor` | 3 |
| `open_premises` | 3 |
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
