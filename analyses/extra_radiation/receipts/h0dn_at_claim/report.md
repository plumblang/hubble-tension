# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-320beef8d2a163eef897f9dd2a6c49a2b22b53bee7628f83e3dc890c9d527565`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `cf8e6d3072359276d28a6f899d0fa66127b84433be3dcf6fc98a8d335a223f29`
- Inputs SHA-256: `9654ac7c1b38012dcf33b3fdb638d11928e0a0eee3d95b9a9d86e65d1e9a2931`
- Body SHA-256: `9b4ddafc90f59b1eaebb9ab0cbc31b917333e3fa23e0d0d03b3a78de58579a6f`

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

  - std.cosmology.hubble_companion_h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::early_cmb BLOCKED(IncompatibleConditioning): `early_cmb_gaussian` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.hubble_companion_h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
