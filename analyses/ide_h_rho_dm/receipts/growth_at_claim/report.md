# Plumb Receipt: `analyses/ide_h_rho_dm/candidate.plumb`

- Attempt: `attempt-ccdc1c27f9c67a2bae58daa40db4e25f55b1ad931e69413fd0d360f292da128f`
- Target: `analyses/ide_h_rho_dm/candidate.plumb`
- IR SHA-256: `fd6e42052258ae0963a981a089ea5b5812c20b4ec591debee585fe5b367b9b20`
- Inputs SHA-256: `ce499a6b910171191b9498628e51e7bdaebc743462c1a8ca15b7343814f93c15`
- Body SHA-256: `cc3382e5ee1d0360e32feb8e7f9166d67af34151516f95122a288d123b2fd877`

## Experiment `growth_at_claim`

Theory `ide_h_rho_dm`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `ide_h_rho_dm  fixed_slice`
- fixed `b = 0.02236`
- fixed `cdm = 0.11722`
- fixed `delta0 = -0.0005`
- fixed `little_h = 0.6856`
- unprobed `M_B, delay`
- unused `M_B, b, cdm, delay, delta0, little_h`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=4`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 8 |

Open premises: `regime.cand.ide_late_dust`, `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
