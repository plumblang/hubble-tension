# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-90fbcb29bfbb0bc4960d27ea11cbd97d248229f1346710edd834308ec8231cdd`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `f9db390e63cc01913b90aa36567603ddb7e9ce81f6d9201401a67800194eacbe`
- Inputs SHA-256: `83a99f64118514418188a4f7d990507e390ffdad9d2de0e878d27e02f62dfc80`
- Body SHA-256: `e245afee109ccadd45d81a0137d177bc030181e38234811ee823f1849abc501e`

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
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=13, ontology=1]
