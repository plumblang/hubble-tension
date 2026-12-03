# Plumb Receipt: `analyses/wess_zumino_dark_radiation/candidate.plumb`

- Attempt: `attempt-60a22546354693928b0b1e7765077c3c530c51dffcd641ebfaf8054d38c81c44`
- Target: `analyses/wess_zumino_dark_radiation/candidate.plumb`
- IR SHA-256: `3826ff5b3561a8f16a2ed803c459f3f34f18f5a850ac4799c8611e4aa8379510`
- Inputs SHA-256: `086341359f5540d1af20ae879b6bb33274a697c2e3e810535031190bf44ae591`
- Body SHA-256: `c0ed7e4963a53f92032805509c524708c418a93e53c9cc9c3e2e8ea3a984379f`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=28, dropped_assumptions=10, candidate_assumptions=7, price=38
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=2]
