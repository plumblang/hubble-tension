# Plumb Receipt: `analyses/extra_radiation/candidate.plumb`

- Attempt: `attempt-cfa69457acd5c444e81c8511cdae0a4da03bf46585541875636b5ff59bd16399`
- Target: `analyses/extra_radiation/candidate.plumb`
- IR SHA-256: `ff43bbf6b5141cedf5d5335f2fb5036f15525efeef49729c34514b4f83547ecb`
- Inputs SHA-256: `4f2266dabba0b7017863a612780aeb7fd844ac3221df0e6a8d682a9e6d546470`
- Body SHA-256: `14cba4f1b69b19b27f5a02056ca8344bf107d439bf93cc8b49208fe7362e54cc`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=0, numeric_literals=9, dropped_assumptions=10, candidate_assumptions=5, price=19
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
