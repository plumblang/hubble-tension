# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-48e221e503d5b846c2d6d4290ee3c52ad9a2074dc0589bee7e8658b2c6a3ff42`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `21094ac9e332fc5e62b3910d8dbb96400f400b6726afe9cb69ae6fcc3a3c2043`
- Inputs SHA-256: `21c31a154ee71b2b842635765cc18ddd7450287c915f1affbb74b1a51d4de9d0`
- Body SHA-256: `9caccfd6726445dd0251fdfcfc32d2be26122cf722a18233105bc3f294d0940e`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=3, numeric_literals=27, dropped_assumptions=8, candidate_assumptions=17, price=38
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Open Goals

8 open: broken_premise=2  unproved_assumption=6

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.cand.classig_output` |  | `regime.cand.classig_output` (regime_approximation) is not discharged: Fixed-point ClassIG outputs from the World Cup uncalibrated CMB+BAO+SN optimizer row. |
| `unproved_assumption` | `regime.cand.emg_distance` |  | `regime.cand.emg_distance` (regime_approximation) is not discharged: At the released optimizer point, use its total Omega_m and a flat matter-plus-Lambda distance law for the late SN and chronometer bins. Residual radiation, scalar energy and variation of the Planck mass are omitted. |
| `unproved_assumption` | `regime.cand.emg_stars` |  | `regime.cand.emg_stars` (regime_approximation) is not discharged: At this optimizer point the standard candle luminosities, calibrator responses and stellar clock calibrations carry over to the late Jordan-frame solution. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `conflict` | 1 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 6 burn-down targets, 4 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=1]
