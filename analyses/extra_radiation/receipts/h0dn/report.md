# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-09bf8980cd294fe704f33a90b002cb52d1802aab06d9927cb60b2748e4d22609`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `7d38155fae7a5140be34c35499690a41fea477975b022a934e8353e4dd00c7bf`
- Inputs SHA-256: `ba50b25b3d6a3ed9a6b63e9453a60deedcfee1fa48ee455a885865266388576f`
- Body SHA-256: `1ffbc21c200c3e6984340549d8e15b484ef5cac5b4628edd6b49e45475d5b094`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=5, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
