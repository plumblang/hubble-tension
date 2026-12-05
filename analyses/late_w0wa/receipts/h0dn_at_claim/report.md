# Plumb Receipt: `analyses/late_w0wa/candidate.plumb`

- Attempt: `attempt-b8996c0961d587dcbda7b12cc64e15653d01cbde6369bea6c5f37ddbf6d12337`
- Target: `analyses/late_w0wa/candidate.plumb`
- IR SHA-256: `6fcd08c5b32ef3756ae088c6edc6cc0af5dc7ad7991d0f97b82501479fba3fd4`
- Inputs SHA-256: `76fc8d64c513456dbc4c2f00f549c7b7fa998050a704eb5767b0d586028b611e`
- Body SHA-256: `aee7c67457bbc4a00df648e7ae3305814eab7ce4a19ee4405601fbc4d8161a8b`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=2, numeric_literals=17, dropped_assumptions=4, candidate_assumptions=23, price=23
- Also: `vacuous`
- Limits Exceeded: limit price <= 12
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.h0dn_flow_cosmography

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 4 |
| `blocked` | 1 |
| `compared` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 COMPARED(chi2.hi=108252544686505225313284657592274999705/10633823966279326983230456482242756608 dimensionless (~10.18002))  [assumptions=18, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb COMPARED(chi2.hi=25285924750100157277570779177151370039751/43556142965880123323311949751266331066368 dimensionless (~0.580536))  [assumptions=18, ontology=3]
  - std.cosmology.expansion.h0dn::global_joint COMPARED(chi2.hi=57212933079348823261814543051160860453/5316911983139663491615228241121378304 dimensionless (~10.760557))  [assumptions=30, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=17, ontology=2]
