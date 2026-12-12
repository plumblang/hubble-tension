# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-224a49d1d097f34dbba34a2f57930ebfbeca38020f0e5be52cc7e8627d1c2a7c`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `6e87184d80002da2ec02d82b675d4b01613ecda6a7c339c878838a955ba41a67`
- Inputs SHA-256: `62fb7ca886ce733cd3043f0f6b792e6ad4e3f32b0e82cd865b0f65a45c4935ae`
- Body SHA-256: `68cf84b676f9a96aa61d83f63462fab43c27256738a9dfbc3661f6a31f4ffb79`

## Experiment `growth_at_claim`

Theory `cold_nede`.
Published fit `cold_nede`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `cold_nede  fixed_slice`
- fixed `b = 0.02296635`
- fixed `bc = 0.15353455`
- fixed `f_nede = 0.1296225`
- fixed `little_h = 0.7146053`
- fixed `log_mass = 2.574423`
- unprobed `M_B, delay`
- unused `f_nede, log_mass`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
- Complexity free_parameters=3, numeric_literals=15, dropped_assumptions=3, candidate_assumptions=13, price=21
- Study admission `rejected`
  - std.cosmology.growth  price <= 12  actual=21  exceeded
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
| `tested_domain` | 10 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
