# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-85c90500bac0cba6ccae3f26c7ca18c7bd040658db5655c9882c4fc12c3acaf8`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `62e2ba6d55b9b399a26228b9f16ac33660084147a313439ab839c7b6781ee800`
- Inputs SHA-256: `f0d4e2b5c48e844c2cc36261df397a147c129383e65914b0461deb41297e5093`
- Body SHA-256: `8c2e76e95659b0d9ad9f7f3fe0a3dee9cb887384adf201aa46002c1535bf5b71`

## Experiment `growth_at_claim`

Theory `varying_electron_mass`.
Published fit `act_me`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass  fixed_slice`
- fixed `b = 0.02269756303`
- fixed `cdm = 0.1199036898`
- fixed `little_h = 0.6949951035`
- fixed `mass_ratio = 1.007901667`
- unprobed `M_B, delay`
- unused `cdm, mass_ratio`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=13, price=16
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
| `tested_domain` | 8 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
