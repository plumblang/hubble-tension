# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-537f55c6d3a0f7e06a5e62a353f70a7138997293d86130ce9c3c7c0acf38abad`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `260522e905c8b372d3c47983b3c2bab18a37ae383686a5dcd2a780ce1f76458f`
- Inputs SHA-256: `001c19250176f3c69454f9cc75df44f80dfe3150df954ccc2ada1e26cbd6362c`
- Body SHA-256: `756cf4566a0bf3c37472a560e1dd6da3a2fb12029dd44a35de7cab9bc4662b2d`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=15, dropped_assumptions=10, candidate_assumptions=6, price=27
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
