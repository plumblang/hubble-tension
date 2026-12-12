# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-6b816224b4d6e93bb90d1e8579a89d01f450ecc8cc38231ea8df4c6e14bbcf77`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `be0f9442e4680bb4b1d768adf272013f95c12e42975f9fb4983df33546ccf156`
- Inputs SHA-256: `12a3e677825eb423098d699237b263beab54164fc23bb5063d905bb67ee55917`
- Body SHA-256: `13f36c87f8e55bb8eb7d543c7583562bf5675028d76edc7a17c431f559f3d5fc`

## Experiment `growth`

Theory `extra_radiation`.
Unfixed coordinates `M_B`, `b`, `cdm`, `delay`, `little_h`, `neff`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `extra_radiation  declared_domain`
- unprobed `little_h, b, M_B, delay, neff, cdm`
- unused `cdm, neff`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=5, dropped_assumptions=3, candidate_assumptions=13, price=12
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=12  met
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
| `tested_domain` | 0 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=3, ontology=1]
