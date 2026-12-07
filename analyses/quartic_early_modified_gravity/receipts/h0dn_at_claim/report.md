# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-1a8c83cf3fd77b77d1d5e0aba2efd2381310e4f1576dd9422f02de50d7cd3467`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `8fb990ef41581c1b496131e6deef78dd3d2334307505f1d906c54c4dba83e361`
- Inputs SHA-256: `329d13deaca1e19667c307059b9c6449f53936fa890f2dba4deb1ae26e3d8cd9`
- Body SHA-256: `f4ea54c7065fd24b1c0fe1cf8070bfb8019599595705dde44ecd2fe6569b901d`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=13, candidate_assumptions=16, price=42
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Open Goals

9 open: broken_premise=3  unproved_assumption=6

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | supply a reviewed bridge granting `regime.h0dn_flow_cosmography` for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.classig_output` |  | `regime.cand.classig_output` (regime_approximation) is not discharged: Fixed-point ClassIG outputs from the World Cup uncalibrated CMB+BAO+SN optimizer row. |
| `unproved_assumption` | `regime.cand.emg_distance` |  | `regime.cand.emg_distance` (regime_approximation) is not discharged: At the released optimizer point, use its total Omega_m and a flat matter-plus-Lambda distance law for the late SN and chronometer bins. Residual radiation, scalar energy and variation of the Planck mass are omitted. |
| `unproved_assumption` | `regime.cand.emg_stars` |  | `regime.cand.emg_stars` (regime_approximation) is not discharged: At this optimizer point the standard candle luminosities, calibrator responses and stellar clock calibrations carry over to the late Jordan-frame solution. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` |  | `regime.h0dn_flow_cosmography` (regime_approximation) is not discharged: Use the released low-redshift flow reduction at q0=-0.55 and j0=1. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

- Assumptions: 0 discharged, 3 postulates, 12 calibration floor, 6 burn-down targets, 5 tested domain

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=1]
