# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-3e343547dc26168a5b3f9971c8f5f0bbeb51db5204471f2150efd9c41e63b7fa`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `a1e2c5856b41faf2409974ebcaaae071c72a08b48efb22524ee577ed1d28447b`
- Inputs SHA-256: `9dbbcee6660fc7db3035e7068d2f3065a4d38dd8599736b5e876214b0bf1b414`
- Body SHA-256: `3f946e9cab395db6a44bdba21f9ab8ace7afc3214193790f5eed81dbd2fe9f3a`

## Experiment `growth`

Theory `late_g_transition`.
Unfixed coordinates `M_B`, `little_h`, `om`, `prior_g`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `late_g_transition  declared_domain`
- unprobed `little_h, om, prior_g, M_B`
- unused `M_B, little_h, om, prior_g`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=4`
- Results are conditional on the recorded premises and apply to the declared domain.
- Complexity free_parameters=4, numeric_literals=2, dropped_assumptions=3, candidate_assumptions=4, price=9
- Study admission `within_limits`
  - std.cosmology.growth  price <= 12  actual=9  met
  - std.cosmology.growth  free_parameters <= 4  actual=4  met

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Kind | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | grant `regime.shapefit_response`, `regime.velocity_index` through a reviewed prediction or rule for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | grant `regime.s8_reduction` through a reviewed prediction or rule for `des_y6_s8` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` | `RegimeApproximation` | — |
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

Open premises: `regime.cand.chandrasekhar_luminosity`, `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=5, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=4, ontology=1]
