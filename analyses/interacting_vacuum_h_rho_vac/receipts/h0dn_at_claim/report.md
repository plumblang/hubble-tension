# Plumb Receipt: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`

- Attempt: `attempt-2059f410f5909123a2df954c97be7ad67233ec47270aabe01e19621e86d6796e`
- Target: `analyses/interacting_vacuum_h_rho_vac/candidate.plumb`
- IR SHA-256: `b1d6fea4bd31e98fc5000a5b06faf3b50c12d649adcfb36fc25b3d9b2f1263a3`
- Inputs SHA-256: `4081b39e32078464a5495ceea36bac8513a7e0b5a33de5904288db4d3539c1a7`
- Body SHA-256: `4eee94f0d9008d8a29d028d6afffe6bf49fe01beaef79ae33308a968a29c22c5`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=6, numeric_literals=193, dropped_assumptions=10, candidate_assumptions=11, price=209
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02237`, `bc = 0.14237`, `beta = 0.2`, `little_h = 0.6732`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=13, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=13, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=22, ontology=2]
