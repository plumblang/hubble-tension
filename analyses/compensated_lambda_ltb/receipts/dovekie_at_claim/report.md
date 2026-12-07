# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-a9997bf7ef27b086d10ae6df4ac4af76785d4ed5e2c3baef6eba31006fd2cd38`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `d1bfe298828278c24c7cb14d2615a9edbbc44a2008aae184268c6eacac6c5b1b`
- Inputs SHA-256: `801608b4d66925b04601fa20dd8605150c850ea1c4e2032eef863b6c109e1658`
- Body SHA-256: `dbf8533cfdcc79ea6c8ff6d6f258acce668d6de872df66db3ac15068ed8b3022`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=10, candidate_assumptions=14, price=36
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: calibration.dovekie_split, calibration.shoes_2022_baseline, regime.template_near_fiducial

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.dovekie::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.dovekie::dovekie_sn / des_dovekie_split_sn` | `calibration.dovekie_split` | supply a reviewed bridge granting `calibration.dovekie_split` for `des_dovekie_split_sn` |
| `broken_premise` | `std.cosmology.expansion.dovekie::shoes_mb / shoes_2022_mb_marginal` | `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` | supply a reviewed bridge granting `calibration.shoes_2022_baseline`, `regime.r22_kinematic_q0j0` for `shoes_2022_mb_marginal` |
| `unproved_assumption` | `regime.cand.drag_transport` |  | `regime.cand.drag_transport` (regime_approximation) is not discharged: The exterior dust carries an initially isotropic, comoving ruler. Its effective early matching and DESI template transfer are unqualified. |
| `unproved_assumption` | `regime.cand.exterior_ray` |  | `regime.cand.exterior_ray` (regime_approximation) is not discharged: Outside the matching radius, use the flat dust-Lambda solution with the redshift and area distance transported across the central patch. |
| `unproved_assumption` | `regime.cand.shallow_distances` |  | `regime.cand.shallow_distances` (regime_approximation) is not discharged: At the rounded Eq. (21) geometry, interpolate the inner distance between the central Hubble slope and boundary distance using P3. Supernova flow corrections and compression require model-specific transfer. |
| `unproved_assumption` | `regime.r22_kinematic_q0j0` |  | `regime.r22_kinematic_q0j0` (regime_approximation) is not discharged: Adopt the R22 flow reduction at q0=-0.55 and j0=1. The full-fit magnitude marginal retains a response to redshift-dependent changes in the flow rows. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

- Assumptions: 0 discharged, 2 postulates, 11 calibration floor, 5 burn-down targets, 8 tested domain

## Findings

  - std.cosmology.expansion.dovekie::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.dovekie::dovekie_sn BLOCKED(IncompatibleConditioning): `des_dovekie_split_sn` is conditioned on `dovekie_22bin_compression` requiring `calibration.dovekie_split`, which the model does not grant  [assumptions=8, ontology=1]
  - std.cosmology.expansion.dovekie::shoes_mb BLOCKED(IncompatibleConditioning): `shoes_2022_mb_marginal` is conditioned on `r22_full_fit_marginal` requiring `calibration.shoes_2022_baseline`, which the model does not grant  [assumptions=11, ontology=1]
