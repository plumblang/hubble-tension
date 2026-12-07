# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-44426d98ee1137918d01eb211fefb22d96e6db4153ac0ccd4e72e2a17281d76d`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `9db22ea2e768742bc2bcae52e965f5a108249bfabd979d70ee944b846e7582c4`
- Inputs SHA-256: `e327fbd80674edf30084d056d54697c1c1df275d9ee3ede153bdbcd4b6935fbe`
- Body SHA-256: `22f0f720b37631137f29fa4c3601d243d4cee1977d739f7ab9f1bc3eea0b1c7c`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=8, dropped_assumptions=6, candidate_assumptions=15, price=18
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial

## Open Goals

7 open: broken_premise=2  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.cand.endpoint_proxy` |  | `regime.cand.endpoint_proxy` (regime_approximation) is not discharged: Acoustic diagnostics use standard fitted drag and recombination epochs. The CMB phase and DESI template transfer require independent calibration. |
| `unproved_assumption` | `regime.cand.late_geometry` |  | `regime.cand.late_geometry` (regime_approximation) is not discharged: At low redshift distances and ages use the flat matter–Lambda approximation, with the massive neutrino counted as matter and the radiation term omitted. |
| `unproved_assumption` | `regime.gl8_quadrature` |  | `regime.gl8_quadrature` (numerical_approximation) is not discharged: Eight-point Gauss-Legendre distance and age evaluation, with residual checked at selected points only. |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 2 |
| `compared` | 1 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 5 burn-down targets, 9 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn COMPARED(chi2=[6541514019168811/281474976710656, 1635378504792655/70368744177664] (~[23.240126, 23.240126]))  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=11, ontology=1]
