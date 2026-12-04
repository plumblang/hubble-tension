# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-3170b6f4aa49f497a5e62561526b28ee3e0025af50fdd33cb9efd8ed479c1872`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `be8c5c99c0c749eb8aaae1da81068068be3e209ff8d2f9bc27e90bf152648cef`
- Inputs SHA-256: `28c9306859aad2b609a584152279814f0bd62cdee554ef256be69d83cb5ad779`
- Body SHA-256: `4123cff10dd4a66be2f15dc15869b64e1e39369c7d8f3fe3055f56c98dd62d88`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=11, candidate_assumptions=2, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, little_h, om, prior_g
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls
- Fixed Parameters: `little_h = 0.6736`, `om = 0.3153`, `prior_g = 0.88`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=13, ontology=1]
