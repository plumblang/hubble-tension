# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-c4e65fd57f165ab66544c8348fb20fce7f4f7e4412a08ab996ab541f724d370a`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `0c41f390a668d9d3b8fa95c912d175585d767ea417ac92cdca69eb9873e02056`
- Inputs SHA-256: `1aa1b7f1fbe219c264c58006e0f26b42d9f28c76acc778f2d0933515d1feb9de`
- Body SHA-256: `b56cd4bb826b648fb3b4afe20e89592bfa150df19c599507c98f4bd7924ef188`

## Experiment `growth_at_claim`

Theory `wess_zumino_dark_radiation`.
Published fit `aloni_wzdr_d_plus`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `wess_zumino_dark_radiation  fixed_slice`
- fixed `b = 0.022718`
- fixed `bc = 0.151518`
- fixed `little_h = 0.714`
- fixed `log_zt = 4.27`
- fixed `n_ir = 0.59`
- unprobed `M_B, delay`
- unused `log_zt, n_ir`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=23, dropped_assumptions=3, candidate_assumptions=15, price=29
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=29  exceeded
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
| `postulates` | 2 |
| `empirical_floor` | 1 |
| `open_premises` | 3 |
| `tested_domain` | 10 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
