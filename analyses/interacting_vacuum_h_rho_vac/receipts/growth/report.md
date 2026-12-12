# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-99e7baeb34ee11b39ad8e7772ef4bbf56c4697cc686011c8cee4a15bd1284e60`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `9c29c61dd75dfbd1db35dbf80ff129e80678b964f9cc797f46a1f236d76e7bb1`
- Inputs SHA-256: `1008e76cc4995a13fb71995f4dc3e8d39d6c3dbe953aa3f0a2a57e71fdea02b3`
- Body SHA-256: `63c380bf9baaedd80f21a634838bbde50931517c4ed328079e2d67bad0ec43fb`

## Experiment `growth`

Theory `interacting_vacuum_h_rho_vac`.
Unfixed coordinates `M_B`, `b`, `bc`, `beta`, `delay`, `little_h`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `interacting_vacuum_h_rho_vac  declared_domain`
- unprobed `little_h, b, M_B, delay, bc, beta`
- unused `M_B, b, bc, beta, delay, little_h`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=6, numeric_literals=193, dropped_assumptions=3, candidate_assumptions=14, price=202
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=202  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=6  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.shapefit_response` | `RegimeApproximation` | — |
| `unproved_assumption` | `regime.stellar_clock` | `RegimeApproximation` | — |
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
| `empirical_floor` | 4 |
| `open_premises` | 4 |
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.stellar_clock`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=2]
