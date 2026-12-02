# Plumb Receipt: `analyses/early_dark_energy/candidate.plumb`

- Attempt: `attempt-7b4189cd3d4b3d7a94bf5c2a463ea4c659d1775b516ff1f6b5266d71f5a6e4ce`
- Target: `analyses/early_dark_energy/candidate.plumb`
- IR SHA-256: `477f85ff35572b2afc74848d8b9305e0a029d897eb54bf3e0ff063c0911e6e8f`
- Inputs SHA-256: `e43cb16dbfd161ca4e37dd56a823f98ad8b78f5baf8fcd4e7c662515e4911ab4`
- Body SHA-256: `61cd77a9622ed886f803dcc241e37e08005a5136e932655c6dac9572174a7f8d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=5, price=23
- Limits Exceeded: limit price <= 12
- Unused Parameters: theta_i
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
