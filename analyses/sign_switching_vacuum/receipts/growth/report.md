# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-d046c67cb02e887eeacd3d58b42a9f37c35972105f82a31b16fd4863ea9b6bf0`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `459575bf5b8c71d9dadff82dd607e1494b395216c828f24952faa545f2a56c61`
- Inputs SHA-256: `624139ee5e1243eefbfcb6c2a34c5e87a023483f0e39c67a947869e0a916dc06`
- Body SHA-256: `45437ed8fff40b052b035d131f3fd4314e801a2848fb1686f9bf219a8105d7af`

## Experiment `growth`

Theory `sign_switching_vacuum`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_coordinate`, `zt`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `sign_switching_vacuum  declared_domain`
- unprobed `little_h, b, cdm, mass_coordinate, zt, M_B, delay`
- unused `M_B, b, cdm, delay, little_h, mass_coordinate, zt`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=7, numeric_literals=97, dropped_assumptions=3, candidate_assumptions=11, price=107
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=107  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=7  exceeded

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.cand.thermal_neutrinos` | `RegimeApproximation` | — |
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
| `open_premises` | 4 |
| `tested_domain` | 0 |

Open premises: `regime.cand.thermal_neutrinos`, `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=6, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=2]
