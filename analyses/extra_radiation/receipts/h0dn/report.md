# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-c075791498a75b78f42e6ec51715dd75e08ec9fae830e13deab376c312b24ef3`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `267e84dabd62ff88907d74017e8cb18d0b7fbe77f51900e242f39805a4941b90`
- Inputs SHA-256: `891112b260e69822c1264d12884336bd2152b266334901e708b5e88a44f3719b`
- Body SHA-256: `8c79e72f4e2bf4be383b21542d76aba70c5a0ae9ceab4ceac1118134f772188b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=5, price=17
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
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=14, ontology=1]
