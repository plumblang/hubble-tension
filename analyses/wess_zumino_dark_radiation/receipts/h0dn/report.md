# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-249f50bfec7647394f4527b3de812e5b4e60395793674cd501eb35046c7f75d0`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `8ab18a16148b530fc43b35ce37bc30b4ed1e0766943598c11052bea255e8ac9a`
- Inputs SHA-256: `ef419618dd3a02192996153e7f536435e84c5673c16ce7abd8f0d917d9dcfab4`
- Body SHA-256: `b1e968e5944e8e7e60764c64aacb58dfabdc655e01030b7b03599e989a01b5d6`

## Audit Summary

- Status: `incomplete`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=23, dropped_assumptions=10, candidate_assumptions=15, price=36
- Also: `unaffected`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Open Goals

8 open: broken_premise=3  unproved_assumption=5

| Kind | Block / Target | Missing / Revoked | Suggested Next Step |
| --- | --- | --- | --- |
| `broken_premise` | `std.cosmology.expansion.h0dn::bao_desi_dr2 / desi_dr2_bao` | `regime.template_near_fiducial` | supply a reviewed bridge granting `regime.template_near_fiducial` for `desi_dr2_bao` |
| `broken_premise` | `std.cosmology.expansion.h0dn::early_cmb / planck_pr4_camspec_compressed` | `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` | supply a reviewed bridge granting `ontology.standard_bbn_recombination`, `regime.early_cmb_compression` for `planck_pr4_camspec_compressed` |
| `broken_premise` | `std.cosmology.expansion.h0dn::h0dn_local / h0dn_v00_h0_mb` | `regime.h0dn_flow_cosmography` | supply a reviewed bridge granting `regime.h0dn_flow_cosmography` for `h0dn_v00_h0_mb` |
| `unproved_assumption` | `regime.cand.wz_acoustic` |  | `regime.cand.wz_acoustic` (regime_approximation) is not discharged: Geometric acoustic diagnostic with the paper's Maxwell-Boltzmann moments, the post-production background extrapolated to the sound-integral origin, and standard fitted epochs. CMB phase, damping and BAO template transfer require separate likelihoods. |
| `unproved_assumption` | `regime.cand.wz_late` |  | `regime.cand.wz_late` (regime_approximation) is not discharged: Distances, clocks and age use the flat matter-plus-Lambda late expansion. The small residual radiation contribution is omitted. |
| `unproved_assumption` | `regime.early_cmb_compression` |  | `regime.early_cmb_compression` (regime_approximation) is not discharged: Standard early physics with late effects marginalized |
| `unproved_assumption` | `regime.h0dn_flow_cosmography` |  | `regime.h0dn_flow_cosmography` (regime_approximation) is not discharged: Use the released low-redshift flow reduction at q0=-0.55 and j0=1. |
| `unproved_assumption` | `regime.template_near_fiducial` |  | `regime.template_near_fiducial` (regime_approximation) is not discharged: Template-based BAO fits are valid only near the fiducial cosmology. |

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

- Assumptions: 0 discharged, 4 postulates, 12 calibration floor, 5 burn-down targets, 12 tested domain

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=2]
