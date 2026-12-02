# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-18a9a40e72cf0995164ea8b7595aa6e9509bf6d4f4f9bdcffca9a3a9e8210a6d`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f1cbb6c4ae007218a51ec1ee8c121d13665ef15c4c89c91a101012c09313ef54`
- Inputs SHA-256: `a59437aa998908cfe7018ddbaf59f9ede13f56d9e9bc10f8a14afa675ab39704`
- Body SHA-256: `c7a9a9478581a193ea90ce021e977cb0797bad851562ac0d3ac8b74ca98a2c98`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=5, dropped_assumptions=10, candidate_assumptions=5, price=17
- Limits Exceeded: limit price <= 12
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=9, ontology=2]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=12, ontology=1]
