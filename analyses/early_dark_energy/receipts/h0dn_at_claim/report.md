# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-100796f560f61ab3d5e0aeae9683f99634a24bc5954c88f878b60c2c8a0f2a1e`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `c4021cbbc03a2d9a38009f07e5dc3b7cde46ec141566696552b33b264a263aa4`
- Inputs SHA-256: `e120875ece1089202c3719f445070e2c1616d64f87d075f9ae765838084dd2ed`
- Body SHA-256: `2432f0f49805ff29b6f9c10e59e3cc744b4cb70f735991387e15345930f9ac86`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial
- Fixed Parameters: `b = 0.022606`, `bc = 0.149966`, `f_c = 0.09`, `little_h = 0.7087`, `log_zc = 3.54`, `theta_i = 2.76`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=19, ontology=1]
