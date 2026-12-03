# Plumb Receipt: `analyses/cold_nede/candidate.plumb`

- Attempt: `attempt-950e591372ac9f206ae8dbb8dfee85cdfcba26868b7a180bba1a8d038f55b7e9`
- Target: `analyses/cold_nede/candidate.plumb`
- IR SHA-256: `daea3e2dc9130aa263427b7963ae82a1a70bb8fffcf4fa0cb40dd7fd9c87076b`
- Inputs SHA-256: `c59ec88be60bcc55977d0273e8dc12b88c1e2a396aab75bb23c6a8f7f4b54483`
- Body SHA-256: `4d3c26f92fd58f8c7dc6f02939ccab54c18d2e1ec4368f8de325614015db7bac`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=20, dropped_assumptions=10, candidate_assumptions=6, price=30
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=10, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
