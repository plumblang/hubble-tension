# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-9bc99a0c2cc6e41a87e47d61fea0edff2a6f087466ce59ad22ae3fc789e1707a`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f10efe2c7d4ddaae71d4e80bc6d40dd4fa1a4624f02056dbfafb0262fd35e063`
- Inputs SHA-256: `c313d0936b09dd177445cbf281bc406dc8e841cf69090e2b7354618592b363f2`
- Body SHA-256: `5a976d484fc11a77a4bf3d22b1d0672a6418e53f088ddc7cf25e023eda71d8b5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=5, price=17
- Also: `vacuous`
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
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
