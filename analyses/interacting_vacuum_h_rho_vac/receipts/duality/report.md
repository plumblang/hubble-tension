# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-81da48610c145348610eab8fdbc87a8e9d8b6c10c8297f1a65af5a4f74408f65`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `c64f2098e6f080d6da5c0ef29b97a0f833c4e96741054f9a4fba06469126c631`
- Inputs SHA-256: `746d897159d221b1a5c81546b0ac25b5e7eda887bc5b0bbe529ab75ac8cec09a`
- Body SHA-256: `18d53b006cb0fdb612660c86e60b61795f4a4131f11e06859bd7968280a229a2`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=194, dropped_assumptions=2, candidate_assumptions=14, price=202
- Also: `unaffected`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: M_B, b, bc, beta, delay, little_h
- Unsatisfied Conditioning: regime.template_near_fiducial

## Open Goals

4 open: broken_premise=1  unproved_assumption=3

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.duality::duality_tilt / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `unproved_assumption` | `regime.flat_lcdm_background` |  | `regime.flat_lcdm_background` (regime_approximation) is not discharged: Spatially flat FLRW radiation + matter + cosmological-constant background. |
| `unproved_assumption` | `regime.stellar_clock` |  | `regime.stellar_clock` (regime_approximation) is not discharged: Galaxy age slopes trace observer proper time with the standard redshift mapping |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 1 |
| `blocked` | 1 |

- Assumptions: 0 discharged, 2 postulates, 5 calibration floor, 3 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.duality::duality_tilt BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
