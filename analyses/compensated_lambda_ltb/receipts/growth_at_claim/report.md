# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-9ad37d4810b00eea9dcc355bc2afe9390952e4b4917dd58fa6b4cf8f250278f9`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `e91ab78d0f4cf25cb154a6256e7a687952013e5a2dbef78a9c245dc5995af608`
- Inputs SHA-256: `e9fcbf76cd9f0218322ce05f7f909a5b7d98bee47a89f8770e900ac34e2298f9`
- Body SHA-256: `ad6ab3eebbcf9ce7149b3a79b979020471d6d52e2f469e0c836ba3d60d181e63`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=3, candidate_assumptions=14, price=28
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, b, delay
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index

## Open Goals

5 open: broken_premise=2  unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.growth::growth_desi / desi_dr1_lrg2_fsigma8` | `regime.shapefit_response`, `regime.velocity_index` | supply a reviewed bridge granting `regime.shapefit_response`, `regime.velocity_index` for `desi_dr1_lrg2_fsigma8` |
| `broken_premise` | `std.cosmology.growth::shear_s8 / des_y6_s8` | `regime.s8_reduction` | supply a reviewed bridge granting `regime.s8_reduction` for `des_y6_s8` |
| `unproved_assumption` | `regime.s8_reduction` |  | `regime.s8_reduction` (regime_approximation) is not discharged: Published flat LCDM S8 reduction with GR Weyl potential and survey nonlinear response |
| `unproved_assumption` | `regime.shapefit_response` |  | `regime.shapefit_response` (regime_approximation) is not discharged: T0 reference-shape screen: fiducial sound rescaling, cold+baryon normalisation and zero shape correction in DESI Eq. 4.10 |
| `unproved_assumption` | `regime.velocity_index` |  | `regime.velocity_index` (regime_approximation) is not discharged: Scale-independent linear growing mode and standard velocity-density continuity |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 2 |
| `blocked` | 2 |

- Assumptions: 0 discharged, 1 postulates, 1 calibration floor, 3 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=4, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=3, ontology=1]
