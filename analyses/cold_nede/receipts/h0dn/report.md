# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-fe9fdcf453785442f62f6a1ec07ee0f8a4b42e5a070f8cf39efa5b8eb8cb17b1`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `539e343a2d64084b802ef1cbb43c7fb4bdee8f7b2cb7239822b3840dbb119286`
- Inputs SHA-256: `f9c776dc6fda9c1ad58b679eb54f525772cc903f6215d789280c85caa0d3cb71`
- Body SHA-256: `f9f75e6db9608856ba09b469744c7ae064fe6f109d3881ecf671cf3fce3dd19e`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=3, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=13, price=28
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=12, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
