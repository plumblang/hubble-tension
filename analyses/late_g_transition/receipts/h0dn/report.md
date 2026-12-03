# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-c187f275a5e4ac910e93463d833d05aeade9b583bda3c758aea3f1c6ab64ca7c`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `c3ce95db621ea34fa482b20e7ca3d1ae8ed50c0fa85b618bd799ec7282b46299`
- Inputs SHA-256: `a6fee5287087662b9a9bab8362e05bf4cd292e6fb40d2bf9b54e336a532c308d`
- Body SHA-256: `dfe4c6f1f2d3aed5637ebddc23dba0554ac5730e0ccc952878b9c5011085af3b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=2, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
