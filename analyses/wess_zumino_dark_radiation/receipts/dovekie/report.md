# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-f0005688dac555d90cbfc63932eb020d1bdc23f3c96aaaaf3cba121a502ed70d`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `3f63a9db4808b84b2d5b1db0d03b6457995725c6462269ad6d87535f11fbd1e0`
- Inputs SHA-256: `77490b0702d4efc4b31b1f35daed1f6fdac6803afcb4e4047c3cff7d91ffb753`
- Body SHA-256: `cccf76c1500468052024ba020faacb9d30dd8ae14ce1fdb1c6be81d50e7f6382`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=23, dropped_assumptions=6, candidate_assumptions=16, price=33
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.cand.wz_acoustic` |  | `regime.cand.wz_acoustic` (regime_approximation) is not discharged: Geometric acoustic diagnostic with the paper's Maxwell-Boltzmann moments, the post-production background extrapolated to the sound-integral origin, and standard fitted epochs. CMB phase, damping and BAO template transfer require separate likelihoods. |
| `unproved_assumption` | `regime.cand.wz_late` |  | `regime.cand.wz_late` (regime_approximation) is not discharged: Distances, clocks and age use the flat matter-plus-Lambda late expansion. The small residual radiation contribution is omitted. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

- Assumptions: 0 discharged, 3 postulates, 11 calibration floor, 5 burn-down targets, 9 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6563353599718271/281474976710656, 6563353599720075/281474976710656] (~[23.317716, 23.317716]))  [assumptions=9, ontology=2]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=12, ontology=2]
