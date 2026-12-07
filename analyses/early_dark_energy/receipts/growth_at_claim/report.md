# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-eb58b20312b0c154db87107dd3b87f6692a26b96ba728258a5927f3fbff01943`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `ebf5ff302ee508332a75cc3c7f03e334e9a90bc3bf47f42c54264f4f4333a09a`
- Inputs SHA-256: `9f3630066df272eb8d20ad27f4fc4f5ddbc58bafdff359ea06544da79c41bda1`
- Body SHA-256: `24333660a52b83d9b67f13d32d8b0f8e1d8d615126d41ae444f412f7cd43c458`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=3, candidate_assumptions=12, price=16
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.s8_reduction, regime.velocity_index
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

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

- Assumptions: 0 discharged, 1 postulates, 1 calibration floor, 3 burn-down targets, 12 tested domain

## Findings

  - std.cosmology.growth::growth_desi BLOCKED(IncompatibleConditioning): `desi_dr1_lrg2_fsigma8` is conditioned on `desi_lrg2_shape_reduction` requiring `regime.velocity_index`, which the model does not grant  [assumptions=10, ontology=1]
  - std.cosmology.growth::shear_s8   BLOCKED(IncompatibleConditioning): `des_y6_s8` is conditioned on `des_y6_s8_reduction` requiring `regime.s8_reduction`, which the model does not grant  [assumptions=9, ontology=1]
