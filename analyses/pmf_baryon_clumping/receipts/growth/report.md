# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-ecc3c3772387b8fdd13d2199ba957f2a6f7d142f375552adf597cbbfbf102812`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `7de837375e70e843947ea2e56f854c8e7c0325db023aec2eea507d034e41b442`
- Inputs SHA-256: `298fe8bdf2241d42085c8eff7fab3f2a9cc05324d01b808dee3773b798877de2`
- Body SHA-256: `ff04268ef5a885071264778c81ae6d2e5d310a5de4d1b51c1078624c7d5fd5c5`

## Experiment `growth`

Theory `pmf_baryon_clumping`.
Unfixed coordinates `M_B`, `b`, `bc`, `delay`, `little_h`, `pmf`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping  declared_domain`
- unprobed `little_h, b, bc, M_B, delay, pmf`
- unused `pmf`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=1, numeric_literals=31, dropped_assumptions=3, candidate_assumptions=8, price=35
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=35  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=1  met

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
