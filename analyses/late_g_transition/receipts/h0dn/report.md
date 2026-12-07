# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-78dea428b08727a60ed57b6e9cd1378e978d6a5ac1463512945ad7df78048e43`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `0ff914d7c436951bc71fecf6c1ccd7143fda267fc5940c6666ac7f00b50c1afb`
- Inputs SHA-256: `08d3e694dcc27dcb7f0ce5b7f3908457af106d10614c202c4390de95dad28233`
- Body SHA-256: `3363a2344229bc15a76f1f73aa726d3d45e3e0982691387be95b74fd7d7f8f56`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=14, candidate_assumptions=4, price=20
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Open Goals

7 open: broken_premise=3  unproved_assumption=4

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `ontology.cold_dark_matter`, `regime.template_near_fiducial` | supply a reviewed bridge granting `ontology.cold_dark_matter`, `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` | supply a reviewed bridge granting `regime.h0dn_flow_cosmography`, `stat.h0dn_gls`, `stat.h0dn_range_projection` for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.chandrasekhar_luminosity` |  | `regime.cand.chandrasekhar_luminosity` (regime_approximation) is not discharged: Standardized SN Ia luminosity scales as the Chandrasekhar mass, G_eff^(-3/2). |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` |  | `regime.h0dn_flow_cosmography` (regime_approximation) is not discharged: Use the released low-redshift flow reduction at q0=-0.55 and j0=1. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

- Assumptions: 0 discharged, 3 postulates, 9 calibration floor, 4 burn-down targets, 0 tested domain

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=10, ontology=1]
