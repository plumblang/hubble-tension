# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-8b3f8b9ef27c332acb2dd71fa8fb0e8172be29c4c817a7853ea0569762719c75`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `0e938cee075af45c111b05e0a4c3ff63264d7b63b3d6b8f3df99875449cbcecf`
- Inputs SHA-256: `26fa5ede429eacfa0e31d4be5f01eba3d98b686ebc1c70ac567ca08223f44e69`
- Body SHA-256: `df52c33d498ad7a72bc7de988b20107d547eca3a2f8ac8f7cc08f754abd60b88`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=1, numeric_literals=5, dropped_assumptions=11, candidate_assumptions=2, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B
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
