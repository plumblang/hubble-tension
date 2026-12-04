# Plumb Receipt: `analyses/compensated_lambda_ltb/candidate.plumb`

- Attempt: `attempt-017619bbd45fc629e5d6438576cd0e31084693a572d93880fbf885639e5abd39`
- Target: `analyses/compensated_lambda_ltb/candidate.plumb`
- IR SHA-256: `981ad014b0595dee2e9553a860a612ea524589020be401b0ca6eee657651f082`
- Inputs SHA-256: `121fb9f3dbd9009373a152ab8f5c0f43ee7e541cfa68913dcc97a5458176aeae`
- Body SHA-256: `1dd06ff371991946206b49e04de58593f6d32eb2768669b5c38c8bfd4d9216bd`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=22, dropped_assumptions=13, candidate_assumptions=14, price=38
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: M_B, delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.template_near_fiducial, stat.h0dn_gls

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=4, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `stat.h0dn_gls`, which the model does not grant  [assumptions=9, ontology=1]
