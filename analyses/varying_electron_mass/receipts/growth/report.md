# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-0a26685c134b657f578b9098112a45a47fc28b9ef17c1c0fd88c72cf24df61c5`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `bd9d84dbd3ede089c30ec6539882881d528ec5fa9ed9d2fcf0958f5a34f447a4`
- Inputs SHA-256: `0dbde1d2c12063dc3cd4e273784b7e2380b7b78a0287e3234a82715077e1d99a`
- Body SHA-256: `e99d158863d3a95068982cc4d9f970019dd842cb736a6290bec23d957c41e7b4`

## Experiment `growth`

Theory `varying_electron_mass`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `mass_ratio`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `varying_electron_mass  declared_domain`
- unprobed `little_h, b, M_B, delay, mass_ratio, cdm`
- unused `cdm, mass_ratio`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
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
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
