# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-619d42daa7a3bd6a435d2d26170d59285c7b4af2e31b28788ddd09e939725cf9`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `8679b7ae6d62fe791e9050251c8aabe9d9a3c68cc946a2b6c6429ffbe92bba15`
- Inputs SHA-256: `b429770ab6e7e88b03af16d2b28428ac4946e1f4801be76153969f1ce8a598a5`
- Body SHA-256: `3fe22b155a2fe76d9555cae58fe195894b0b31c249d42569b9d2a35fcfafa2ee`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=13, candidate_assumptions=12, price=30
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=17, ontology=2]
