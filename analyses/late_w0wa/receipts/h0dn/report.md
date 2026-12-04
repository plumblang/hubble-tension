# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-69edd80c11173def71b125e9fd31898564e430636d9d035d5dfeef0814f15b1f`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `63d3843c713e5960d83696116060ba581dbd46c7f35d46d2ea76d05aca28393c`
- Inputs SHA-256: `0e0e9e59c3935c753a3c6641a87bfe69ea52abcfd867f78aa65e6ccbb93c386b`
- Body SHA-256: `f2de6f688336520fbb62032d6ca752471f9aaf3baf20e53bb6a58ca173f8d8f9`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=10, dropped_assumptions=10, candidate_assumptions=9, price=27
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=12, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=17, ontology=2]
