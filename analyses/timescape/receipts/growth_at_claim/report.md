# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-309b26a52f49bd1d3e933f0938af8af0437257eefaac4e3d05fd3c5dc65650a3`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `e3806594f143167b5b55a31c96fe04c896a0b82e6199a2cbb16d7a6cb4e2eb9e`
- Inputs SHA-256: `b81ba6a6f0bd9e4d4467dcdcbdb3abb2bd5fd334b96f87eb73741a525caa8387`
- Body SHA-256: `4fe2de368f7271eee8abcd37bd023eb0c0818317ded2b62bc2646cb3b3c73cef`

## Experiment `growth_at_claim`

Theory `timescape`.
Published fit `lane_timescape`.
Unfixed coordinates `H_bare`, `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `timescape  fixed_slice`
- fixed `F = 0.675`
- unprobed `M_B, H_bare, delay`
- unused `F, H_bare, M_B, delay`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=4, numeric_literals=21, dropped_assumptions=3, candidate_assumptions=6, price=28
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=28  exceeded
  - std.cosmology.growth  free_parameters <= 4  actual=4  met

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
| `tested_domain` | 2 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
