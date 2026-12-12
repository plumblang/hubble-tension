# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-d01222f91bd35d5a1dc6333d7cadcd738c1034df9fcf049df1f91426fbe7c2e0`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `d84b9b6170c71a05d2a4a9f8a76e065c23b3f6bb79822b45e981170ecd5b157c`
- Inputs SHA-256: `95c1462128a0c419641b6e37480bf655ccfb6cfcfad7e907d51a10135aef1452`
- Body SHA-256: `cb3d76c8dfc007eab2d9840c394048a8954dc2bd3f5cfab7e7bf3654e3c29e6f`

## Experiment `growth`

Theory `ide_h_rho_dm`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `delta0`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `ide_h_rho_dm  declared_domain`
- unprobed `little_h, b, cdm, delta0, M_B, delay`
- unused `M_B, b, cdm, delay, delta0, little_h`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=6, numeric_literals=82, dropped_assumptions=3, candidate_assumptions=9, price=91
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=91  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=6  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.cand.ide_late_dust` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 0 |

Open premises: `regime.cand.ide_late_dust`, `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
