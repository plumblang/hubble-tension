# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-491ef37d2205bb9fac6f74cc3f6f5c84e8204e3188cb76af1bdc8e1a2725a8f8`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `755763d4fe353cfa89e8da41bb05348e86026d0a2b08a90bb80e4b5431d5e3a4`
- Inputs SHA-256: `55b1c651f7d208de746923d4a1ab8323894ddeae2d77deb816e9a5c19fc6e4ec`
- Body SHA-256: `c8661a8046d4c44eb07d3ee34d23006542968b03c25330f839834396a605a1b9`

## Experiment `growth_at_claim`

Theory `early_dark_energy`.
Published fit `jhaveri`.
Unfixed coordinates `M_B`, `delay`.

## Audit Summary

- Status: `incomplete`
- Next Action: `check_conditioning`
- empirical `undetermined`
- scope `incomplete`
- surplus `not_assessed`
- domain `early_dark_energy  fixed_slice`
- fixed `b = 0.022606`
- fixed `bc = 0.149966`
- fixed `f_c = 0.09`
- fixed `little_h = 0.7087`
- fixed `log_zc = 3.54`
- fixed `theta_i = 2.76`
- unprobed `M_B, delay`
- unused `f_c, log_zc, theta_i`
- missing premises `regime.s8_reduction, regime.shapefit_response, regime.velocity_index`
- premises `open=3`
- Results are conditional on the recorded premises and apply to this fixed slice only.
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
| `unproved_assumption` | `regime.s8_reduction` | `regime` | — |
| `unproved_assumption` | `regime.shapefit_response` | `regime` | — |
| `unproved_assumption` | `regime.velocity_index` | `regime` | — |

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
| `tested_domain` | 12 |

Open premises: `regime.s8_reduction`, `regime.shapefit_response`, `regime.velocity_index`

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  by consistency_graph  [assumptions=10, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  by consistency_graph  [assumptions=9, ontology=1]
