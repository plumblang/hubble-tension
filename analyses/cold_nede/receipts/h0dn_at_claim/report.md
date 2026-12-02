# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-502986e048e38bc9a45ba828f6f95d62cc0c8b76180834dfe3645391848eb529`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `21049b175a1d07a823e37f42190caad8cdb96033dc70c2da90d62c3e0234312c`
- Inputs SHA-256: `563ae75ac1cc6798d73a9f3c2cc0c9ff2b6abdff49a05d635c46b5342561f58d`
- Body SHA-256: `ed2e3b354751ac2dcb6262efd6d7fb9667779582a4834b915ddcac0bd03a39d0`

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
