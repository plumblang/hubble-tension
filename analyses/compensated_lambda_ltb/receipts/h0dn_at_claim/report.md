# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-9e20a5cb34b44dceae3dc9a4f506c21bc323b4ae57da8ff4eafb158326a41c93`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `592811b8656eb92f5a9d29f6ce1f9722e0f7d46a1c17fa46a02e9de6fc225960`
- Inputs SHA-256: `c8e92b7b8bf9e1f3c1a6f2ce59d797253abed29276795a78ff18f4890d0bdce4`
- Body SHA-256: `8ade1aa5efca63c7735c5549dceef6575976aa7e995c27e11d0233bfe0cb2a43`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=21, dropped_assumptions=10, candidate_assumptions=4, price=34
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=8, ontology=1]
