# Plumb Receipt: `analyses/varying_electron_mass/candidate.plumb`

- Attempt: `attempt-7c7dacf6f1325e022a548347162b1efb278e328c5a2af2e73374aa6b20af934d`
- Target: `analyses/varying_electron_mass/candidate.plumb`
- IR SHA-256: `a547fb0a82647fade17745ac90dfd0a9bde5a27ccdba3083586876c5738eb9a2`
- Inputs SHA-256: `4848ec1e25fe64c56b894541eac92d63f71c6fa33033ea4fcf2a344aa9c3b4d0`
- Body SHA-256: `d6f50e5563a6db1500c34ea03497f5b7b4b4e4233287009f01f04d1609fa7609`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=20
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
