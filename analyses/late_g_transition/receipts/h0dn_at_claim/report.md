# Plumb Receipt: `analyses/late_g_transition/candidate.plumb`

- Attempt: `attempt-1c793bfbcdecdfde0c5926f240f6c22492cb2a9965d6d100b5edfcc94cc6d235`
- Target: `analyses/late_g_transition/candidate.plumb`
- IR SHA-256: `778d63067a4ba2e52a5e1b50a773bbb2216be9b80b4ba78a547711662447ef97`
- Inputs SHA-256: `642103955ed71777e052b2e80a44570be03285397175a535aea6e4a7c94659d0`
- Body SHA-256: `f48c685dce5af539b43486d4774f6c097047722aaebc27622d12dafcddb8e599`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=2, dropped_assumptions=14, candidate_assumptions=4, price=20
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
