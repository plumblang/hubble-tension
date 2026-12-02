# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-bed697a9f71200c122e54d315b03928a43e8ae60dc732e169f6725d8bf988c76`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `774cb1ce1e5072966914dff94a993c85c4d7822e9741245c462f53fa92687f1a`
- Inputs SHA-256: `3677ae4f60820e6a0b7f4a8999561e5cfbcdbb4d2f312ea1c1e8adc017659433`
- Body SHA-256: `5198dc6c47b6cd250797c4a25488f7a01045faf487e964ca3204707bdde19f3f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=10, candidate_assumptions=6, price=30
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
