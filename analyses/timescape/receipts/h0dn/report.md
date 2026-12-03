# Plumb Receipt: `analyses/timescape/candidate.plumb`

- Attempt: `attempt-5db38d60290d70358f112937b4c67aeeb2dc9a284e362b60f992768afcdda96f`
- Target: `analyses/timescape/candidate.plumb`
- IR SHA-256: `18a3d24a6715c14b0431a07bc0ebb75379dfc71d4747dfaf7939caeaf0c3a13d`
- Inputs SHA-256: `f93d2389a0273122fad7731dc91758625c5951883eb2baf17e081e4842ca2785`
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
