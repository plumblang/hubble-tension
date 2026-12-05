# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-d1f461d7f6fe82901b5a91dc48e90fa57cfccaa9d6e7567f779952bfe69aef9e`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `f7eee1772cace3d4473fd8754811fe8ba62f4a9280fcbda1b47f568ea9b97588`
- Inputs SHA-256: `f78318b07a91b0bd137059f2d9a3e6bcc218af532d5923d97ea4b432570aa210`
- Body SHA-256: `090f39ea6b12bd2dc89eaf4aee3383ef9527de792b98d4cbfd388fff37f013bc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=14, candidate_assumptions=6, price=40
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
