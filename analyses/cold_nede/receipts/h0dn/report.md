# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-ad4d5e07e10321b5652812e371d67ab7e6a44e1be194a4205a8ea694b5ad2daf`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `53d98633643ffb3fab2d3341aab89fb5d3de0f582320f381f3005c2192c85896`
- Inputs SHA-256: `ba692c39c8f9969b8c3b7726411188f58ee9736b126b64ac21da0b85896a6cfc`
- Body SHA-256: `a75ac988cf609f54ff4cd3ab27edd76463bdef9bd7338ab196ffea9e33e55df2`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=6, price=27
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
