# Plumb Receipt: `analyses/pmf_baryon_clumping/candidate.plumb`

- Attempt: `attempt-08b29e9671f2023469fe99855770c9a168484b44ab08103e3a37d399a4a82480`
- Target: `analyses/pmf_baryon_clumping/candidate.plumb`
- IR SHA-256: `14f1a8dfae2a78ad370ebca8a3b5e5508ff5f329917d87f4cbe15c0a9b40af64`
- Inputs SHA-256: `27742543b5092a0faee213ef4e8a0068ddcdcf9d12f94009ec746ba494be9c13`
- Body SHA-256: `8cafbf48681e08784c0771736c207d8164f19cb9d74eb27078fc3b3a0a7cbdd0`

## Audit Summary

- Status: `contradicted`
- Next Action: `retire`
- Complexity: free_parameters=2, numeric_literals=32, dropped_assumptions=6, candidate_assumptions=10, price=40
- Also: `incomplete`, `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.r22_kinematic_q0j0, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02279`, `bc = 0.14199`, `little_h = 0.6993`, `pmf = 9.6e-16 T`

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
| `conflict` | 1 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 4 burn-down targets, 14 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn CONFLICT(CertifiedEnclosure): a certified block lower bound exceeds its budget throughout the parameter domain  [assumptions=9, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `regime.r22_kinematic_q0j0`, which the model does not grant  [assumptions=15, ontology=1]
