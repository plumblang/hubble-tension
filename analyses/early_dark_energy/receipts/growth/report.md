# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-0472ef46287079f6aa1bf7d16481ce0227b749da1977b0d7406a113b137d6b8c`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `fd11c58ae34dedecab4626ce89b3a64b78e54e6bb3bef8207eb7ee10207a4503`
- Inputs SHA-256: `f4b2a676998fd1f6b66735e808f3b112823cb533ad73831c2ced8de3a6074c1b`
- Body SHA-256: `d1d1ab41b87c08157b72099b384f90429c2a6625ccadef5b6186682c7124e201`

## Experiment `growth`

Theory `early_dark_energy`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `f_c`, `little_h`, `log_zc`, `theta_i`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, f_c, log_zc, theta_i`
- unused `f_c, log_zc, theta_i`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=12, price=16
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=16  exceeded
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
