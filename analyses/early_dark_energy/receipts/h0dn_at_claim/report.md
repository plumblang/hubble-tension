# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-94c227bd7ad390629d23e86d171f78067275fffe4d046893d06e7a49a27d901f`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `26cd2fe33c38191bb4c75326452357387a4ef65f1c21b16778562b89efea85f5`
- Inputs SHA-256: `a1b50e5d3e7ac110f188cf9f09f06a1445c65d980cabc0ebfac61ee0573a5540`
- Body SHA-256: `3e1476e83813853f2db9d564ec4fa28ec4f2b9807661d5d20c9a0b0c995766aa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=16, dropped_assumptions=10, candidate_assumptions=5, price=26
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
