# Plumb Receipt: `analyses/sign_switching_vacuum/candidate.plumb`

- Attempt: `attempt-d5ff32e37573181031f655a8eb0ab56e16446c66a6d6dc1a4eb82717b6f052f4`
- Target: `analyses/sign_switching_vacuum/candidate.plumb`
- IR SHA-256: `cec6d9409160b990306d126c07e8e7559c1ad40ca2d06cf3c4a3460dbcbcb368`
- Inputs SHA-256: `736a320b81885320663d16ad91459f60ce3f26a075b88a671bd3146b8e02b131`
- Body SHA-256: `de5c7c7e2bd63b8bbc774c2ab130871b2597c7479cc1b86dfe24889177a51649`

## Audit Summary

- Status: `uncovered`
- Next Action: `escalate_tier`
- Complexity: free_parameters=7, numeric_literals=98, dropped_assumptions=13, candidate_assumptions=11, price=118
- Also: `vacuous`
- Limits Exceeded: limit price <= 12, limit free_parameters <= 4
- Unused Parameters: delay
- Unsatisfied Conditioning: regime.early_cmb_compression, regime.h0dn_flow_cosmography, regime.template_near_fiducial

## Coverage

| Class | Count |
| --- | ---: |
| total_obligations | 3 |
| `blocked` | 3 |

## Findings

  - std.cosmology.expansion.h0dn::bao_desi_dr2 BLOCKED(IncompatibleConditioning): `desi_dr2_bao` is conditioned on `fiducial_lcdm_template` requiring `regime.template_near_fiducial`, which the model does not grant  [assumptions=11, ontology=2]
  - std.cosmology.expansion.h0dn::early_cmb BLOCKED(IncompatibleConditioning): `planck_pr4_camspec_compressed` is conditioned on `early_lcdm` requiring `regime.early_cmb_compression`, which the model does not grant  [assumptions=11, ontology=3]
  - std.cosmology.expansion.h0dn::h0dn_local BLOCKED(IncompatibleConditioning): `h0dn_v00_h0_mb` is conditioned on `h0dn_v00_h0_mb_proj` requiring `regime.h0dn_flow_cosmography`, which the model does not grant  [assumptions=16, ontology=2]
