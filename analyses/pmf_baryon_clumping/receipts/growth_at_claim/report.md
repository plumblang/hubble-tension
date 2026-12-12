# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-3e6868b51a73af6ba1bcadd9387f1a2315da4dba11df6b19f328808579a22111`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `ab4940272d9ff1b068a310b9dd972e12c70ec93388d91ed871ff0624a0639882`
- Inputs SHA-256: `e4f98faf450ae45feb18287a7385b45b2e40abc1ce226e951c33703370ed2383`
- Body SHA-256: `8eb5a04e5bffdc76ed397efdf5979621ab49f4c07070db5027000308a2e155c9`

## Experiment `growth_at_claim`

Theory `pmf_baryon_clumping`.
Published fit `jedamzik_pmf_shoes_medians`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `pmf_baryon_clumping  fixed_slice`
- fixed `b = 0.02279`
- fixed `bc = 0.14199`
- fixed `little_h = 0.6993`
- fixed `pmf = 9.6e-16 T`
- unprobed `M_B, delay`
- unused `pmf`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `tested_domain` | 8 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=8, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=7, ontology=1]
