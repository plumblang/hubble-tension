# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-20a31daa2636ba5b2f0a343dffe2b65c178bdc54099e3a26cec014433fb76e62`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `5be636fa43b70c881ca769e6b0358e25c5e394bf2b691fe9d97f73fdecce4eb3`
- Inputs SHA-256: `4ed3a0b8c2f7f4441a81540b8ff47663e834e8c947c0507570f58050a4e0bd13`
- Body SHA-256: `fae05724f3da1dc6f5c27e90233f1221d6a3ceacd92e2e0aebbf949cca367c18`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=23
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
