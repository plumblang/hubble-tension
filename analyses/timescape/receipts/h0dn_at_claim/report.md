# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-b71e243be97266cc2df6194b64b59cffd49a674a821a45c0749fef0838876129`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `f319a6e8556f5487fce74a9a46b9f7b8f69e1fd9bb65897b0c12666803573bfb`
- Inputs SHA-256: `3d59dd1d56b7ad7680c502b8ab972e52f0a4714cdec6f7f7f3ce35d260d9e282`
- Body SHA-256: `2a62c4cdad961b3223db7e9f29049b4bbb939aeffba7350ec99b1168cf00ecf5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=14, candidate_assumptions=6, price=40
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: F, H_bare, M_B, delay
- Unsatisfied Conditioning: ontology.cold_dark_matter, regime.early_cmb_compression, stat.h0dn_gls
- Fixed Parameters: `F = 0.675`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=6, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=5, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=10, ontology=1]
