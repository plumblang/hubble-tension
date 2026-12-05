# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-66487226cc746d942dad0e45ab5878b89476cd5c4cc1812fdfa388e88e2c8df0`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `83837ace8b854f50509f609041801523ed4a0d24642ce3acb327a68e857c87a2`
- Inputs SHA-256: `9d980fea18e50ee6c7fac07c25a37c8d58abb3c16a857e8b70807bba0616a2bc`
- Body SHA-256: `3c4ef517f7049ed22b56646dcc2cf6e11ddc127ea80c66d88fa5539e4badfe18`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=12, price=23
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
