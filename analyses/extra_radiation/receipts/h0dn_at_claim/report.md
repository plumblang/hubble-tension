# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-f4c5edba943e5eddadd48394a9ebd88fbace0a150a01d8f9d9940106b5a422c4`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `50739ff66a58e8ae81e99a45185f2c462a44f826d3d6279d01ed2a1f4bcfb44b`
- Inputs SHA-256: `bdc335de85f25229af9e0fff2c9f565adff727c659b761773fe8957e3433c2be`
- Body SHA-256: `29c0f03d3a966554c27ecf1def8802ed15a9a2d993ca066bdab6840b14119187`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=5, price=17
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial
- Fixed Parameters: `b = 0.02235638308`, `cdm = 0.1146573917`, `little_h = 0.6686827166`, `neff = 2.833508707`

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=17, ontology=1]
