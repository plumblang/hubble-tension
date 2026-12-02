# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-aa6ca59443d82467afa89ae783e14856ecfaded8de3b009a9fc7122c10054dcd`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `72bffd0ea5e954e1ad9ed030c993a07f64c2aa67ef35167130ff50b955bf480a`
- Inputs SHA-256: `f9f543f40d34b2a2c01d007efd578ad042bd7027a0fdaad20b934c025822655d`
- Body SHA-256: `fec03c758fc046511f42c64f9bd3611fe5798e094d322017c43cfe74b4f08c59`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=8, price=27
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=2]
