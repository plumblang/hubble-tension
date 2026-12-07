# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-cc664b783a3a9de2a82ab794b3d087dab4551aff87bb5c0289dd16351e1a5dc4`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `7d7895dcc76f63adb764b786325c7d72eddfced6ca4df1bf47e89be4c825ae4d`
- Inputs SHA-256: `e309e3193dbd330bdb077638b43110376bad48bcd2e9f8589105fc589ad3713f`
- Body SHA-256: `21ae2fb971eb6f2cdf912a2fd4aacbd87afb75f18c0e8395771bd9075ae0af40`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=13, candidate_assumptions=14, price=38
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial, stat.h0dn_gls

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` | supply a reviewed bridge granting `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.drag_transport` |  | `regime.cand.drag_transport` (regime_approximation) is not discharged: The exterior dust carries an initially isotropic, comoving ruler. Its effective early matching and DESI template transfer are unqualified. |
| `unproved_assumption` | `regime.cand.exterior_ray` |  | `regime.cand.exterior_ray` (regime_approximation) is not discharged: Outside the matching radius, use the flat dust-Lambda solution with the redshift and area distance transported across the central patch. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` |  | `regime.h0dn_flow_cosmography` (regime_approximation) is not discharged: Use the released low-redshift flow reduction at q0=-0.55 and j0=1. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

- Assumptions: 0 discharged, 3 postulates, 9 calibration floor, 5 burn-down targets, 3 tested domain

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
