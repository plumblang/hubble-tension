# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-40c5225dc240d2e998ba1f05819d80b3025b4785c78a908678911e7831c48cdd`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `db5f03e007f39941fe4f962861c1dba8b3dc958797a588504d9499dfbb754915`
- Inputs SHA-256: `f7948b04593f49dbe05bb9f446d82fd6bd4d43fc2aedc82e99b46474485e7abb`
- Body SHA-256: `ca82a5020a88d3de32923f476f5e820171b72a8af16323427c1a078d03cfd187`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=22, dropped_assumptions=11, candidate_assumptions=1, price=37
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

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `ontology.cold_dark_matter`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
