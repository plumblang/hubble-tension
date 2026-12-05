# Plumb Receipt: `analyses/quartic_early_modified_gravity/candidate.plumb`

- Attempt: `attempt-bebe141ed6f194eb77a766f257ad344da6e3fe6c1c9ed8673fd0dfe6ce567515`
- Target: `analyses/quartic_early_modified_gravity/candidate.plumb`
- IR SHA-256: `3580ecc95af93961c36443eace422818a6900d4d16598678bb2c45a3090c4e0e`
- Inputs SHA-256: `483ad5c2fcbd1d107c24cbea47df53f142a271874970dd331fb9c62c9e4cc4c2`
- Body SHA-256: `52f053eeaa36236ad6cd37f578b683fe160236ebf974446cf7e7b3d3cb4ee7fa`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=27, dropped_assumptions=13, candidate_assumptions=16, price=42
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=8, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=7, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=15, ontology=1]
