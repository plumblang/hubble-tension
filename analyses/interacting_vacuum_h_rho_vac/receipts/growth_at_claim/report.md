# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-7e04f5b46c901b2f076172855f4a5a305a1ea85529df34a947b310cb23170723`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `cd793ee407b9cf848a4b1a5ea2304a4071c04730c9e5c4b4540cac1ec9e0c7d5`
- Inputs SHA-256: `8fd7136f052b4daf65d5f874419debf5528fb6b91e38387ed36ff3a5f1aa44d3`
- Body SHA-256: `952413a5f2c0b7b03827ade36ddb3d89d3b2177e15e8a82ff7b0a701deee44c6`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=3, candidate_assumptions=14, price=203
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.02237`, `bc = 0.14237`, `beta = 0.2`, `little_h = 0.6732`

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | supply a reviewed bridge granting `regime.shapefit_response`, `regime.velocity_index` for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | supply a reviewed bridge granting `regime.s8_reduction` for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` |  | `regime.s8_reduction` (regime_approximation) is not discharged: Published flat LCDM S8 reduction with GR Weyl potential and survey nonlinear response |
| `unproved_assumption` | `regime.shapefit_response` |  | `regime.shapefit_response` (regime_approximation) is not discharged: T0 reference-shape screen: fiducial sound rescaling, cold+baryon normalisation and zero shape correction in DESI Eq. 4.10 |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.velocity_index` |  | `regime.velocity_index` (regime_approximation) is not discharged: Scale-independent linear growing mode and standard velocity-density continuity |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

- Assumptions: 0 discharged, 2 postulates, 4 calibration floor, 4 burn-down targets, 8 tested domain

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=12, ontology=2]
