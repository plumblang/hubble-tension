# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-b09ebf2b71f5fc5d27072f90292dbf8f4f48afc1af12d069b7f95805c4b8b6e0`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `7a05dae5ba9b3dc010c62a6fb717c8df4bb43493d946ff610c5490e289d014c0`
- Inputs SHA-256: `89dea1164d4b76b624ae81aeaa0ab10971fda4d4d0e635121276f52db1ff31a7`
- Body SHA-256: `91a7a4a6e7cf6ac51cb4574264797e2af363d1f76e03be2be5cb6baa2c6a67fc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=4, numeric_literals=6, dropped_assumptions=10, candidate_assumptions=13, price=20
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
