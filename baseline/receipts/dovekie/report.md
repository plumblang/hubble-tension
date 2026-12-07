# Plumb Receipt: `baseline/candidate.plumb`

- Attempt: `attempt-48d32fdc9bd82204f3901eb2b744dcaf4cb447e3cce62c681d75902d6217cdb1`
- Target: `baseline/candidate.plumb`
- IR SHA-256: `e8b83ddd569fe5e4131e91ea538392a415d8576006a30fd0346729dbf8c97898`
- Inputs SHA-256: `a9dd2cc70bd178773e62bad9e809299db6074291bbb6d668b63657b68fc70060`
- Body SHA-256: `2132c90ccd6b4d16f405f87d99801f6d27fc4a27f0270270e0925ca7cb981493`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=3, dropped_assumptions=0, candidate_assumptions=8, price=4
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0

## Open Goals

8 open: broken_premise=1  unproved_assumption=7

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.blackbody_photon_gas` |  | `regime.blackbody_photon_gas` (regime_approximation) is not discharged: The CMB monopole is a Planck spectrum, so its energy density is a_rad * T^4. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.hyrec_camb_epochs` |  | `regime.hyrec_camb_epochs` (regime_approximation) is not discharged: Standard drag and optical-depth epochs from local HyRec-2 fits with CAMB convention offsets |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.radiation_matter_drag` |  | `regime.radiation_matter_drag` (regime_approximation) is not discharged: Relativistic neutrinos and negligible early dark energy |
| `unproved_assumption` | `regime.single_momentum_neutrino` |  | `regime.single_momentum_neutrino` (regime_approximation) is not discharged: Relativistic neutrinos in the early sound integral and single-momentum massive species in the distance |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

- Assumptions: 0 discharged, 1 postulates, 12 calibration floor, 7 burn-down targets, 11 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 COMPARED(chi2.hi=129387057347084830157627424440867552165/5316911983139663491615228241121378304 dimensionless (~24.335001))  [assumptions=13, ontology=1]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=6, ontology=0]
  - std.cosmology.expansion.dovekie::global_joint COMPARED(chi2=[346038557579289067899/9223372036854775808, 86509639394837454943/2305843009213693952] (~[37.517576, 37.517576]))  [assumptions=21, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=10, ontology=0]
