# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-2300e2d562207602c5b4c3fc43529f35a8d0fd5c41dd0b44978c31f70ed46059`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `a0963c959a94686135631bf421c46d9563e7998698d3ce056495f89278b81d40`
- Inputs SHA-256: `f970db5eae9245254f733cae3a9ce5391b9eeaaeb499db08d1fdc0d70ea9effc`
- Body SHA-256: `e2d6384d22cd34384d731c98f875e1c0e755bf4d4f5655534866208555b9a59d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=11, candidate_assumptions=1, price=37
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
