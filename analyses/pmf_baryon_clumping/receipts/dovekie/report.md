# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-a1d3baf605bc0074b26af165e3ed65d99e5664a6874d4d798363d02bf2fb1e86`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `c89d924cc0ccc0c8b0316601deadd069af4907bd5445dd6e13afea1b3f7aac71`
- Inputs SHA-256: `babd224728a5c33849b541dfa1bf8bbea87aa6e52ef1720c9217c6be01bcef03`
- Body SHA-256: `8a891ae7ba8f3d489ed3e1c513aed319fb8ebfb0cbc004110652ae6bb15f41c2`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=32, dropped_assumptions=6, candidate_assumptions=10, price=40
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Open Goals

6 open: broken_premise=2  unproved_assumption=4

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.cand.mhd_endpoints` |  | `regime.cand.mhd_endpoints` (regime_approximation) is not discharged: Interpolate drag and last-scattering redshift shifts from the mean MHD ionization histories at the simulation cosmology. Transfer to other densities and neglect of realization scatter lack uniform error bounds. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 4 burn-down targets, 8 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[455014443281793/17592186044416, 7280231092510561/281474976710656] (~[25.864577, 25.864577]))  [assumptions=7, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
