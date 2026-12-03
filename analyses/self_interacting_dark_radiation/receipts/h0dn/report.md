# Plumb Receipt: `analyses/self_interacting_dark_radiation/candidate.plumb`

- Attempt: `attempt-fb3d90d04b6183a38ebe70d41f07c798336883c35b68f88bb481d00ce2fa368b`
- Target: `analyses/self_interacting_dark_radiation/candidate.plumb`
- IR SHA-256: `2910973288341c3eeba1e54b0b623396d3af162b156989c423d932f8f9f0715d`
- Inputs SHA-256: `fa9b1d3124f828e7caacc32fc467059ee27bf58d3851c93f25860ea65528d58b`
- Body SHA-256: `baef96c6de947785e51dc3bb18b6a4d0da7b24d84ce55cf38fd7ebdc789ed692`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=7, dropped_assumptions=10, candidate_assumptions=6, price=19
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
