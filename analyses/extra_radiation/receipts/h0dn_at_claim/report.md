# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-e9f48e1d8bdf9091e6d6a777b83eb7bf8f1f2cad0af8fe13ed55100c6724bdb0`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `d915af848d4e531cefb629db25eaaf0e0ad67c44794d479c65b931175f27e697`
- Inputs SHA-256: `f0ab5725f9b85b8037f1d96bc8cb5efa10ace00cb522f3b241f8a5c614a2e054`
- Body SHA-256: `3dbf32a5afa701f7f307ff18af9036a371f3bb15184903b1b3e59570913a07cc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=10, candidate_assumptions=5, price=19
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
