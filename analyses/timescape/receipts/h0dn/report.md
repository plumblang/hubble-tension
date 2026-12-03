# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-7475963f01deba0e93081961f70605e953b69bd98595f5c700d6761c1162da8f`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `18a3d24a6715c14b0431a07bc0ebb75379dfc71d4747dfaf7939caeaf0c3a13d`
- Inputs SHA-256: `280185820282baed79b6de51196dd135777422ec2107e0064839f0f38d86b67b`
- Body SHA-256: `b918a1323dc55ad6b1924c1523e3778457de56bb087c6738cfdf7054e58c53dd`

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
